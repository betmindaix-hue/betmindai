# backend/app/models/analytics_event.py

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.db.session import Base


class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True)

    event_name = Column(String, index=True)
    endpoint = Column(String, nullable=True)

    variant = Column(String, nullable=True)  # A / B
    is_premium = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)