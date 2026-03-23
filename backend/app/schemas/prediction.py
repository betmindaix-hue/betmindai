from pydantic import BaseModel
from typing import List, Optional


class BetRecommendationSchema(BaseModel):
    market: str
    probability: float
    odds: float
    edge: float
    stake: float
    confidence: int


class PredictionSchema(BaseModel):
    prediction_text: str
    confidence_score: int
    risk_level: Optional[str] = None


class MatchPredictionResponse(BaseModel):
    fixture_id: int

    home_team: str
    away_team: str

    prediction: PredictionSchema

    probabilities: Optional[dict] = None
    odds: Optional[dict] = None

    bet_recommendations: List[BetRecommendationSchema] = []