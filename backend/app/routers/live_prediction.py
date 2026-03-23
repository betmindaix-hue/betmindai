# backend/app/routers/live_prediction.py

from fastapi import APIRouter, Depends
from typing import Dict, Any

from app.services.live_prediction_engine import LivePredictionEngine
from app.core.premium import require_premium_user


router = APIRouter(prefix="/live-prediction", tags=["live-prediction"])

engine = LivePredictionEngine()


@router.post("/predict")
def live_predict(
    payload: Dict[str, Any],
    user=Depends(require_premium_user),
) -> Dict[str, Any]:

    match_data = payload.get("match_data", {})
    odds = payload.get("odds", {})

    result = engine.predict_live(match_data, odds)

    return result