# backend/app/routers/leaderboard.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.core.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


# =========================
# MOCK / BASIC LEADERBOARD
# =========================
@router.get("/")
def get_leaderboard(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> List[dict]:
    """
    Frontend endpoint:
    GET /leaderboard

    Şimdilik mock + user bazlı veri döner.
    İleride performance / ROI / profit üzerinden hesaplanacak.
    """

    users = db.query(User).limit(20).all()

    leaderboard = []

    for u in users:
        leaderboard.append(
            {
                "user_id": u.id,
                "email": u.email,
                "profit": getattr(u, "total_profit", 0),
                "bankroll": getattr(u, "bankroll", 0),
                "win_rate": 50,  # placeholder
            }
        )

    # profit’e göre sırala
    leaderboard.sort(key=lambda x: x["profit"], reverse=True)

    return leaderboard