from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.prediction_service import PredictionService


router = APIRouter(prefix="/analysis", tags=["analysis"])


class MatchAnalysisRequest(BaseModel):
    home_team: str
    away_team: str


@router.post("/match")
def analyze_match(req: MatchAnalysisRequest):
    try:
        match = {
            "fixture_id": 0,
            "home_team": req.home_team,
            "away_team": req.away_team,
            "odds": {},
            "home_stats": {},
            "away_stats": {},
            "home_lineup": [],
            "away_lineup": [],
            "home_shots": [],
            "away_shots": [],
            "home_elo": 1500,
            "away_elo": 1500,
            "form_diff": 0,
        }

        return PredictionService.generate_prediction(match)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Match analysis failed: {str(e)}",
        )