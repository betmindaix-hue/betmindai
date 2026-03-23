from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime

from app.db.session import Base


class Performance(Base):
    __tablename__ = "performance"

    id = Column(Integer, primary_key=True, index=True)

    total_bets = Column(Integer, default=0)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)

    profit = Column(Float, default=0.0)

    created_at = Column(DateTime, default=datetime.utcnow)