from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.analytics_event import AnalyticsEvent
from app.core.deps import get_current_user
from app.services.analytics_service import AnalyticsService


router = APIRouter(prefix="/analytics", tags=["analytics"])


# =========================
# EVENT TRACKING
# =========================
@router.post("/track")
def track_event(
    payload: dict,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    try:
        event_name = payload.get("event")

        if not event_name:
            raise HTTPException(status_code=400, detail="Missing event name")

        event = AnalyticsEvent(
            user_id=user.id if user else None,
            event_name=event_name,
            endpoint=payload.get("endpoint"),
            variant=payload.get("variant"),
            is_premium=str(payload.get("is_premium")),
        )

        db.add(event)
        db.commit()

        return {"status": "ok"}

    except Exception:
        db.rollback()
        raise


# =========================
# ADMIN ONLY DASHBOARD
# =========================
@router.get("/summary")
def get_summary(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    # 🔥 ADMIN CHECK
    if not getattr(user, "is_admin", False):
        raise HTTPException(
            status_code=403,
            detail="Admin access required",
        )

    return AnalyticsService.get_summary(db)