# backend/app/services/analytics_service.py

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.analytics_event import AnalyticsEvent


class AnalyticsService:

    @staticmethod
    def get_summary(db: Session):
        total_events = db.query(func.count(AnalyticsEvent.id)).scalar()

        purchases = db.query(func.count(AnalyticsEvent.id)).filter(
            AnalyticsEvent.event_name == "purchase_success"
        ).scalar()

        views = db.query(func.count(AnalyticsEvent.id)).filter(
            AnalyticsEvent.event_name == "GET"
        ).scalar()

        # 🔥 A/B breakdown
        variant_data = db.query(
            AnalyticsEvent.variant,
            func.count(AnalyticsEvent.id)
        ).group_by(AnalyticsEvent.variant).all()

        variant_summary = {
            v[0]: v[1] for v in variant_data if v[0]
        }

        return {
            "total_events": total_events,
            "total_views": views,
            "total_purchases": purchases,
            "variants": variant_summary,
        }