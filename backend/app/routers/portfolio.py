# backend/app/routers/portfolio.py

from fastapi import APIRouter, Depends
from typing import Dict, Any, List

from app.services.portfolio_optimizer import PortfolioOptimizer
from app.core.premium import require_premium_user


router = APIRouter(prefix="/portfolio", tags=["portfolio"])


# 🔒 PREMIUM ONLY
@router.post("/optimize")
def optimize_portfolio(
    payload: Dict[str, Any],
    user=Depends(require_premium_user),
):

    bankroll = payload.get("bankroll", 100)
    bets = payload.get("bets", [])

    optimized = PortfolioOptimizer.optimize(
        bankroll=bankroll,
        bets=bets
    )

    return {
        "bankroll": bankroll,
        "optimized_bets": optimized
    }