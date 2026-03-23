from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.db.session import Base


class Bet(Base):
    __tablename__ = "bets"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    fixture_id = Column(Integer, index=True)

    prediction = Column(String, nullable=False)

    odds = Column(Float, nullable=False)
    stake = Column(Float, nullable=False)

    result = Column(String, default="pending")  # pending / win / loss

    created_at = Column(DateTime(timezone=True), server_default=func.now())