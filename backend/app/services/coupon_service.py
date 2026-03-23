from typing import List, Dict, Any

from sqlalchemy.orm import Session

from app.models.coupon import Coupon
from app.services.prediction_service import PredictionService


class CouponService:

    MIN_EDGE = 0.03
    MIN_ODD = 1.2

    @staticmethod
    def _to_float(value: Any, default: float = 0.0) -> float:
        if value is None:
            return default
        if isinstance(value, (int, float)):
            return float(value)
        try:
            return float(str(value))
        except Exception:
            return default

    @staticmethod
    def _normalize_selection_from_prediction(
        prediction: Dict[str, Any]
    ) -> Dict[str, Any] | None:
        recommendations = prediction.get("bet_recommendations") or []
        if not recommendations:
            return None

        sorted_recommendations = sorted(
            [
                item for item in recommendations
                if isinstance(item, dict)
            ],
            key=lambda x: float(x.get("edge", 0) or 0),
            reverse=True,
        )

        if not sorted_recommendations:
            return None

        best = sorted_recommendations[0]

        odd = CouponService._to_float(best.get("odds"), 0.0)
        edge = CouponService._to_float(best.get("edge"), 0.0)

        if odd < CouponService.MIN_ODD:
            return None

        if edge < CouponService.MIN_EDGE:
            return None

        home_team = str(prediction.get("home_team", "")).strip()
        away_team = str(prediction.get("away_team", "")).strip()

        if not home_team or not away_team:
            return None

        return {
            "fixture_id": prediction.get("fixture_id"),
            "home_team": home_team,
            "away_team": away_team,
            "prediction": prediction.get("prediction_text", ""),
            "market": best.get("market", ""),
            "selection": best.get("market", ""),
            "odd": round(odd, 2),
            "confidence_score": CouponService._to_float(
                prediction.get("confidence_score"),
                0.0,
            ),
        }

    @staticmethod
    def generate_coupon(
        matches: List[Dict[str, Any]],
        max_matches: int = 4
    ) -> Dict[str, Any]:
        predictions: List[Dict[str, Any]] = []

        for match in matches:
            if not isinstance(match, dict):
                continue

            try:
                prediction = PredictionService.generate_prediction(match)
                if not isinstance(prediction, dict):
                    continue

                selection = CouponService._normalize_selection_from_prediction(
                    prediction
                )

                if selection is None:
                    continue

                predictions.append(selection)

            except Exception:
                continue

        predictions.sort(
            key=lambda x: float(x.get("confidence_score", 0) or 0),
            reverse=True,
        )

        selected = predictions[:max_matches]

        total_odds = 1.0
        for item in selected:
            total_odds *= CouponService._to_float(item.get("odd"), 1.0)

        average_confidence = (
            sum(
                CouponService._to_float(item.get("confidence_score"), 0.0)
                for item in selected
            ) / len(selected)
            if selected else 0.0
        )

        return {
            "coupon_name": "Günün Kuponu",
            "coupon_type": "daily",
            "match_count": len(selected),
            "total_odds": round(total_odds, 2) if selected else 0.0,
            "average_confidence": round(average_confidence, 2),
            "selections": selected,
            "matches": selected,
        }

    @staticmethod
    def create_coupon(
        db: Session,
        user_id: int,
        name: str,
        items: List[Dict[str, Any]],
        total_odds: float,
        average_confidence: float,
    ) -> Coupon:
        normalized_name = (name or "").strip() or "Kaydedilmiş Kupon"

        coupon = Coupon(
            user_id=user_id,
            name=normalized_name,
            items=items,
            total_odds=CouponService._to_float(total_odds, 0.0),
            average_confidence=CouponService._to_float(average_confidence, 0.0),
            status="saved",
        )

        db.add(coupon)
        db.commit()
        db.refresh(coupon)

        return coupon

    @staticmethod
    def list_user_coupons(
        db: Session,
        user_id: int,
    ) -> List[Coupon]:
        return (
            db.query(Coupon)
            .filter(Coupon.user_id == user_id)
            .order_by(Coupon.created_at.desc(), Coupon.id.desc())
            .all()
        )

    @staticmethod
    def delete_coupon(
        db: Session,
        user_id: int,
        coupon_id: int,
    ) -> bool:
        coupon = (
            db.query(Coupon)
            .filter(
                Coupon.id == coupon_id,
                Coupon.user_id == user_id,
            )
            .first()
        )

        if not coupon:
            return False

        db.delete(coupon)
        db.commit()
        return True

    @staticmethod
    def serialize_coupon(coupon: Coupon) -> Dict[str, Any]:
        items = coupon.items or []
        normalized_items = []

        for item in items:
            if isinstance(item, dict):
                normalized_items.append({
                    "fixture_id": item.get("fixture_id"),
                    "home_team": item.get("home_team", ""),
                    "away_team": item.get("away_team", ""),
                    "prediction": item.get("prediction", ""),
                    "market": item.get("market", ""),
                    "selection": item.get("selection", ""),
                    "odd": CouponService._to_float(item.get("odd") or item.get("odds")),
                    "confidence_score": CouponService._to_float(
                        item.get("confidence_score") or item.get("confidence")
                    ),
                })

        return {
            "id": coupon.id,
            "name": coupon.name,
            "items": normalized_items,
            "total_odds": round(CouponService._to_float(coupon.total_odds), 2),
            "average_confidence": round(
                CouponService._to_float(coupon.average_confidence),
                2,
            ),
            "created_at": coupon.created_at.isoformat() if coupon.created_at else None,
        }