from fastapi import APIRouter

from app.services.odds_movement_tracker import OddsMovementTracker


router = APIRouter(prefix="/odds-metrics", tags=["odds-metrics"])


@router.get("/{fixture_id}/history")
def get_odds_history(fixture_id: int):

    return OddsMovementTracker.get_history(fixture_id)


@router.get("/{fixture_id}/movement")
def get_odds_movement(fixture_id: int):

    return OddsMovementTracker.get_movement(fixture_id)


@router.get("/{fixture_id}/sharp-money")
def get_sharp_money(fixture_id: int):

    return OddsMovementTracker.detect_sharp_money(fixture_id)