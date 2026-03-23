from sqlalchemy.orm import Session
from typing import Dict

from app.models.bet import Bet


class BetTrackingService:

    @staticmethod
    def record_bet(
        db: Session,
        user_id: int,
        fixture_id: int,
        prediction: str,
        odds: float,
        stake: float,
    ):
        existing = db.query(Bet).filter(
            Bet.user_id == user_id,
            Bet.fixture_id == fixture_id
        ).first()

        if existing:
            return existing

        bet = Bet(
            user_id=user_id,
            fixture_id=fixture_id,
            prediction=prediction,
            odds=odds,
            stake=stake,
            result="pending"
        )

        db.add(bet)
        db.commit()
        db.refresh(bet)

        return bet

    @staticmethod
    def settle_bet(
        db: Session,
        user_id: int,
        fixture_id: int,
        result: str
    ):
        bet = db.query(Bet).filter(
            Bet.user_id == user_id,
            Bet.fixture_id == fixture_id
        ).first()

        if not bet:
            return

        bet.result = result
        db.commit()

    @staticmethod
    def get_performance(
        db: Session,
        user_id: int
    ) -> Dict:

        bets = db.query(Bet).filter(Bet.user_id == user_id).all()

        if not bets:
            return {
                "total_bets": 0,
                "win_rate": 0,
                "profit": 0,
                "roi": 0,
            }

        settled = [b for b in bets if b.result in ("win", "loss")]

        wins = len([b for b in settled if b.result == "win"])
        losses = len([b for b in settled if b.result == "loss"])

        total_bets = len(settled)

        total_stake = sum(b.stake for b in settled)

        profit = 0

        for b in settled:
            if b.result == "win":
                profit += b.stake * (b.odds - 1)
            else:
                profit -= b.stake

        win_rate = (wins / total_bets * 100) if total_bets else 0
        roi = (profit / total_stake * 100) if total_stake else 0

        return {
            "total_bets": total_bets,
            "win_rate": round(win_rate, 2),
            "profit": round(profit, 2),
            "roi": round(roi, 2),
        }