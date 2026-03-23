from fastapi import APIRouter
from typing import List, Dict, Any

from app.services.backtest_evaluator import BacktestEvaluator

router = APIRouter(prefix="/backtest", tags=["backtest"])


@router.post("/")
def run_backtest(predictions: List[Dict[str, Any]]):
    """
    Body:
    [
      {
        "prediction_text": "home_win",
        "actual_result": "home_win",
        "confidence_score": 72,
        "odds": {"home_win": 2.1},
        "clv": 0.08
      }
    ]
    """
    return BacktestEvaluator.evaluate(predictions)