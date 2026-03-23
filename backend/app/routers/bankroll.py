from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.core.deps import get_current_user

router = APIRouter(prefix="/bankroll", tags=["bankroll"])


class BankrollPlanRequest(BaseModel):
    bankroll: float
    fraction: float = 0.25
    max_bets: int = 5


def _build_plan(bankroll: float, fraction: float, max_bets: int):
    bankroll = max(bankroll, 0)
    fraction = max(fraction, 0)
    max_bets = max(max_bets, 1)

    unit_stake = round((bankroll * fraction) / max_bets, 2) if bankroll > 0 else 0.0
    total_stake = round(unit_stake * max_bets, 2)
    total_stake_pct = round((total_stake / bankroll) * 100, 2) if bankroll > 0 else 0.0

    bets = []
    for i in range(max_bets):
        bets.append(
            {
                "home_team": f"Match {i + 1} Home",
                "away_team": f"Match {i + 1} Away",
                "market_text": "Value Bet",
                "odd": 1.80 + (i * 0.05),
                "edge": 0.04 + (i * 0.01),
                "recommended_stake": unit_stake,
                "recommended_stake_pct": round((unit_stake / bankroll) * 100, 2)
                if bankroll > 0
                else 0.0,
                "confidence_score": 65 + i,
                "risk_level": "medium" if i < 3 else "high",
            }
        )

    return {
        "bankroll": bankroll,
        "bet_count": len(bets),
        "total_stake": total_stake,
        "total_stake_pct": total_stake_pct,
        "bets": bets,
    }


@router.post("/plan")
def create_bankroll_plan(
    payload: BankrollPlanRequest,
    user=Depends(get_current_user),
):
    return _build_plan(
        bankroll=payload.bankroll,
        fraction=payload.fraction,
        max_bets=payload.max_bets,
    )


@router.get("/plan")
def get_bankroll_plan_preview(
    user=Depends(get_current_user),
):
    return _build_plan(
        bankroll=1000,
        fraction=0.25,
        max_bets=5,
    )