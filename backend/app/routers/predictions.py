from typing import Dict, Any, List
import uuid

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from app.services.queue_service import QueueService
from app.services.api_football_service import ApiFootballService
from app.services.prediction_service import PredictionService
from app.core.deps import get_current_user
from app.core.limits import FREE_DAILY_PREDICTION_LIMIT


router = APIRouter(prefix="/predictions", tags=["predictions"])

queue = QueueService()


class PredictionJobRequest(BaseModel):
    match_data: Dict[str, Any]
    odds: Dict[str, float] | None = None


class PredictionJobResponse(BaseModel):
    job_id: str
    status: str


def _is_premium_user(user: Any) -> bool:
    if user is None:
        return False

    return bool(
        getattr(user, "is_premium", False)
        or getattr(user, "is_vip", False)
        or getattr(user, "is_admin", False)
    )


async def _build_real_prediction_feed() -> List[Dict[str, Any]]:
    service = ApiFootballService()

    try:
        matches = await service.get_today_matches()
    except Exception as e:
        print("Prediction feed get_today_matches error:", e)
        matches = []

    predictions: List[Dict[str, Any]] = []

    for match in matches:
        try:
            fixture = match.get("fixture", {})
            teams = match.get("teams", {})
            league = match.get("league", {})

            fixture_id = fixture.get("id")
            home_team = teams.get("home", {}).get("name")
            away_team = teams.get("away", {}).get("name")

            if not fixture_id or not home_team or not away_team:
                continue

            try:
                odds = await service.get_match_odds(fixture_id)
            except Exception as odds_error:
                print(f"Odds fetch error for fixture {fixture_id}: {odds_error}")
                odds = {}

            match_data = {
                "fixture_id": fixture_id,
                "date": fixture.get("date"),
                "league": league.get("name"),
                "home_team": home_team,
                "away_team": away_team,
                "home_logo": teams.get("home", {}).get("logo"),
                "away_logo": teams.get("away", {}).get("logo"),
                "odds": odds,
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

            prediction = PredictionService.generate_prediction(match_data)
            predictions.append(prediction)

        except Exception as e:
            print("Single match prediction error:", e)
            continue

    predictions.sort(
        key=lambda item: int(
            (((item.get("prediction") or {}).get("confidence_score", 0)) or 0)
        ),
        reverse=True,
    )

    return predictions


@router.get("/")
async def get_predictions(user=Depends(get_current_user)):
    premium = _is_premium_user(user)

    feed = await _build_real_prediction_feed()

    return PredictionService.build_daily_predictions(
        matches=feed,
        premium=premium,
        free_limit=FREE_DAILY_PREDICTION_LIMIT,
    )


@router.get("/daily")
async def get_daily_predictions(user=Depends(get_current_user)):
    premium = _is_premium_user(user)

    feed = await _build_real_prediction_feed()

    return PredictionService.build_daily_predictions(
        matches=feed,
        premium=premium,
        free_limit=FREE_DAILY_PREDICTION_LIMIT,
    )


@router.get("/value-bets")
async def get_value_bets(user=Depends(get_current_user)):
    premium = _is_premium_user(user)

    feed = await _build_real_prediction_feed()

    result = PredictionService.build_daily_predictions(
        matches=feed,
        premium=premium,
        free_limit=FREE_DAILY_PREDICTION_LIMIT,
    )

    return PredictionService.build_value_bets(result)


@router.post("/enqueue", response_model=PredictionJobResponse)
def enqueue_prediction(
    payload: PredictionJobRequest,
    user=Depends(get_current_user),
):
    try:
        if not _is_premium_user(user):
            raise HTTPException(
                status_code=403,
                detail="Premium required to generate predictions",
            )

        job_id = str(uuid.uuid4())

        job_payload = {
            "job_id": job_id,
            "match_data": payload.match_data,
            "odds": payload.odds or {},
        }

        queue.push_job(job_payload)

        return {
            "job_id": job_id,
            "status": "queued",
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to enqueue prediction job: {str(e)}",
        )