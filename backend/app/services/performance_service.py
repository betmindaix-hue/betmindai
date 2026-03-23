from sqlalchemy.orm import Session
from typing import Dict

from app.services.bet_tracking_service import BetTrackingService


class PerformanceService:

    @staticmethod
    def record_prediction(
        db: Session,
        user_id: int,
        fixture_id: int,
        prediction: str,
        odds: float,
        stake: float
    ):
        BetTrackingService.record_bet(
            db=db,
            user_id=user_id,
            fixture_id=fixture_id,
            prediction=prediction,
            odds=odds,
            stake=stake,
        )

    @staticmethod
    def settle_prediction(
        db: Session,
        user_id: int,
        fixture_id: int,
        is_win: bool
    ):
        result = "win" if is_win else "loss"

        BetTrackingService.settle_bet(
            db=db,
            user_id=user_id,
            fixture_id=fixture_id,
            result=result,
        )

    @staticmethod
    def get_user_performance(
        db: Session,
        user_id: int
    ) -> Dict:

        return BetTrackingService.get_performance(
            db=db,
            user_id=user_id,
        )