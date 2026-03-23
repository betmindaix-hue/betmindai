# backend/app/routers/dashboard.py

from fastapi import APIRouter, Depends
from typing import Dict, Any

from app.services.bet_tracking_service import BetTrackingService
from app.services.model_accuracy_service import ModelAccuracyService
from app.services.backtest_engine import BacktestEngine
from app.core.premium import require_premium_user


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


# 🟢 FREE
@router.get("/performance")
def get_performance() -> Dict[str, Any]:

    bets = BetTrackingService.bets

    total_bets = len(bets)

    wins = len([b for b in bets if b.get("result") == "win"])
    losses = len([b for b in bets if b.get("result") == "loss"])

    total_profit = sum([
        b.get("profit", 0)
        for b in bets
    ])

    win_rate = (wins / total_bets * 100) if total_bets else 0

    return {
        "total_bets": total_bets,
        "wins": wins,
        "losses": losses,
        "win_rate": round(win_rate, 2),
        "total_profit": round(total_profit, 2)
    }


# 🟢 FREE
@router.get("/clv")
def get_clv():
    return BetTrackingService.get_clv_summary()


# 🔒 PREMIUM ONLY
@router.post("/accuracy")
def get_accuracy(
    payload,
    user=Depends(require_premium_user),
):
    return ModelAccuracyService.evaluate(payload)


# 🔒 PREMIUM ONLY
@router.post("/backtest")
def run_backtest(
    payload,
    user=Depends(require_premium_user),
):
    return BacktestEngine.run(payload)