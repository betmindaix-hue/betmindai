from pydantic import BaseModel


class BetRecommendation(BaseModel):
    market: str
    probability: float
    odds: float
    stake: float
    edge: float
    confidence: int