from datetime import datetime
from typing import Optional, Any

from pydantic import BaseModel, Field


class CouponItem(BaseModel):
    fixture_id: Optional[int] = None
    home_team: str
    away_team: str
    prediction: str
    market: Optional[str] = None
    selection: Optional[str] = None
    odd: float
    confidence_score: Optional[float] = None
    extra: dict[str, Any] = {}


class CouponCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    items: list[CouponItem]
    total_odds: float = Field(gt=0)
    average_confidence: Optional[float] = None


class CouponResponse(BaseModel):
    id: int
    name: str
    items: list[CouponItem]
    total_odds: float
    average_confidence: Optional[float]
    created_at: datetime

    model_config = {"from_attributes": True}