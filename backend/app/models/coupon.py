from datetime import datetime

from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship

from app.db.session import Base


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    name = Column(String, nullable=False, default="Kaydedilmiş Kupon")
    items = Column(JSON, nullable=False, default=list)

    total_odds = Column(Float, default=0.0)
    average_confidence = Column(Float, default=0.0)

    status = Column(String, default="saved")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="coupons")