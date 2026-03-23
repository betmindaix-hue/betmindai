from datetime import datetime
from typing import Optional

from app.models.subscription import Subscription
from app.models.user import User
from app.db.session import SessionLocal
from app.config import settings

try:
    import stripe
    STRIPE_AVAILABLE = True
except ImportError:
    stripe = None
    STRIPE_AVAILABLE = False

if STRIPE_AVAILABLE:
    stripe.api_key = settings.STRIPE_SECRET_KEY


# Basit in-memory idempotency.
# Tek instance için iş görür; production scale-out ortamında kalıcı store tercih edilir.
PROCESSED_EVENTS = set()


class PaymentService:
    @staticmethod
    def _ensure_stripe_available():
        if not STRIPE_AVAILABLE:
            raise RuntimeError("Stripe package is not installed")

        if not settings.STRIPE_SECRET_KEY:
            raise RuntimeError("STRIPE_SECRET_KEY is not configured")

    @staticmethod
    def _get_frontend_base_url() -> str:
        base_url = (
            getattr(settings, "FRONTEND_BASE_URL", "")
            or getattr(settings, "APP_BASE_URL", "")
            or "http://localhost:3000"
        ).rstrip("/")
        return base_url

    @staticmethod
    def _get_subscription_by_stripe_ref(db, stripe_subscription_id: Optional[str]) -> Optional[Subscription]:
        if not stripe_subscription_id:
            return None

        return (
            db.query(Subscription)
            .filter(
                Subscription.provider == "stripe",
                Subscription.provider_subscription_id == stripe_subscription_id,
            )
            .first()
        )

    @staticmethod
    def _get_user_by_id(db, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def _activate_subscription(db, user: User, stripe_subscription_id: str, expires_at: datetime) -> None:
        sub = PaymentService._get_subscription_by_stripe_ref(db, stripe_subscription_id)

        if not sub:
            sub = (
                db.query(Subscription)
                .filter(
                    Subscription.user_id == user.id,
                    Subscription.provider == "stripe",
                )
                .order_by(Subscription.id.desc())
                .first()
            )

        if sub:
            sub.provider = "stripe"
            sub.provider_subscription_id = stripe_subscription_id
            sub.plan_name = "premium"
            sub.status = "active"
            sub.expires_at = expires_at
        else:
            sub = Subscription(
                user_id=user.id,
                provider="stripe",
                provider_subscription_id=stripe_subscription_id,
                plan_name="premium",
                status="active",
                expires_at=expires_at,
            )
            db.add(sub)

        user.is_premium = True

    @staticmethod
    def _deactivate_subscription(db, stripe_subscription_id: str, status: str) -> None:
        sub = PaymentService._get_subscription_by_stripe_ref(db, stripe_subscription_id)
        if not sub:
            return

        sub.status = status
        sub.expires_at = datetime.utcnow()

        user = PaymentService._get_user_by_id(db, sub.user_id)
        if user:
            user.is_premium = False

    @staticmethod
    def create_checkout_session(user_id: int):
        PaymentService._ensure_stripe_available()

        price_id = getattr(settings, "STRIPE_PRICE_ID", "")
        if not price_id:
            raise RuntimeError("STRIPE_PRICE_ID is not configured")

        frontend_base_url = PaymentService._get_frontend_base_url()

        return stripe.checkout.Session.create(
            payment_method_types=["card"],
            mode="subscription",
            line_items=[{"price": price_id, "quantity": 1}],
            success_url=f"{frontend_base_url}/success",
            cancel_url=f"{frontend_base_url}/cancel",
            metadata={"user_id": str(user_id)},
        )

    @staticmethod
    def handle_webhook(payload, sig_header):
        PaymentService._ensure_stripe_available()

        if not settings.STRIPE_WEBHOOK_SECRET:
            raise RuntimeError("STRIPE_WEBHOOK_SECRET is not configured")

        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            settings.STRIPE_WEBHOOK_SECRET,
        )

        event_id = event.get("id")
        if event_id in PROCESSED_EVENTS:
            return
        PROCESSED_EVENTS.add(event_id)

        db = SessionLocal()

        try:
            event_type = event["type"]
            data = event["data"]["object"]

            if event_type == "checkout.session.completed":
                metadata = data.get("metadata") or {}
                raw_user_id = metadata.get("user_id")
                stripe_subscription_id = data.get("subscription")

                if not raw_user_id:
                    raise RuntimeError("Stripe checkout session missing metadata.user_id")

                if not stripe_subscription_id:
                    raise RuntimeError("Stripe checkout session missing subscription id")

                user_id = int(raw_user_id)
                user = PaymentService._get_user_by_id(db, user_id)
                if not user:
                    raise RuntimeError(f"User not found for checkout completion: user_id={user_id}")

                stripe_sub = stripe.Subscription.retrieve(stripe_subscription_id)
                expires_at = datetime.utcfromtimestamp(
                    stripe_sub["current_period_end"]
                )

                PaymentService._activate_subscription(
                    db=db,
                    user=user,
                    stripe_subscription_id=stripe_subscription_id,
                    expires_at=expires_at,
                )

                db.commit()

            elif event_type == "customer.subscription.deleted":
                stripe_subscription_id = data.get("id")
                if not stripe_subscription_id:
                    raise RuntimeError("Subscription deleted event missing subscription id")

                PaymentService._deactivate_subscription(
                    db=db,
                    stripe_subscription_id=stripe_subscription_id,
                    status="canceled",
                )
                db.commit()

            elif event_type == "customer.subscription.updated":
                stripe_subscription_id = data.get("id")
                if not stripe_subscription_id:
                    raise RuntimeError("Subscription updated event missing subscription id")

                current_period_end = data.get("current_period_end")
                if not current_period_end:
                    raise RuntimeError("Subscription updated event missing current_period_end")

                sub = PaymentService._get_subscription_by_stripe_ref(db, stripe_subscription_id)
                if not sub:
                    raise RuntimeError(
                        f"Subscription not found for stripe subscription id: {stripe_subscription_id}"
                    )

                expires_at = datetime.utcfromtimestamp(current_period_end)
                sub.status = "active"
                sub.expires_at = expires_at

                user = PaymentService._get_user_by_id(db, sub.user_id)
                if user:
                    user.is_premium = True

                db.commit()

        except Exception:
            db.rollback()
            raise
        finally:
            db.close()