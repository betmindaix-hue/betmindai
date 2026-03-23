from fastapi import APIRouter, Depends
from typing import List, Dict, Any

from app.services.api_football_service import ApiFootballService
from app.services.prediction_service import PredictionService
from app.core.premium import require_premium_user

router = APIRouter(prefix="/live", tags=["live"])


@router.get("/matches")
async def get_live_matches() -> List[Dict[str, Any]]:
    service = ApiFootballService()

    try:
        matches = await service.get_live_matches()
    except Exception as e:
        print("LIVE MATCH FETCH ERROR:", e)
        matches = []

    result = []

    for match in matches:
        fixture = match.get("fixture", {})
        teams = match.get("teams", {})
        league = match.get("league", {})
        goals = match.get("goals", {})
        status = fixture.get("status", {})

        result.append(
            {
                "fixture_id": fixture.get("id"),
                "league": league.get("name"),
                "minute": status.get("elapsed"),
                "status": status.get("short"),
                "status_long": status.get("long"),
                "home_team": teams.get("home", {}).get("name"),
                "away_team": teams.get("away", {}).get("name"),
                "home_logo": teams.get("home", {}).get("logo"),
                "away_logo": teams.get("away", {}).get("logo"),
                "goals": {
                    "home": goals.get("home"),
                    "away": goals.get("away"),
                },
            }
        )

    return result


@router.get("/predictions")
async def get_live_predictions(
    user=Depends(require_premium_user),
) -> List[Dict[str, Any]]:

    service = ApiFootballService()

    try:
        matches = await service.get_live_matches()
    except Exception as e:
        print("LIVE MATCH FETCH ERROR:", e)
        matches = []

    predictions = []

    for match in matches:
        fixture = match.get("fixture", {})
        teams = match.get("teams", {})
        league = match.get("league", {})
        goals = match.get("goals", {})
        status = fixture.get("status", {})

        fixture_id = fixture.get("id")
        home = teams.get("home", {}).get("name")
        away = teams.get("away", {}).get("name")

        if not fixture_id or not home or not away:
            continue

        match_data = {
            "fixture_id": fixture_id,
            "home_team": home,
            "away_team": away,
            "league": league.get("name"),
            "minute": status.get("elapsed"),
            "status": status.get("short"),
            "status_long": status.get("long"),
            "home_logo": teams.get("home", {}).get("logo"),
            "away_logo": teams.get("away", {}).get("logo"),
            "goals": {
                "home": goals.get("home"),
                "away": goals.get("away"),
            },
            "odds": {},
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

        try:
            prediction = PredictionService.generate_prediction(match_data)
            prediction["league"] = league.get("name")
            prediction["minute"] = status.get("elapsed")
            prediction["status"] = status.get("short")
            prediction["status_long"] = status.get("long")
            prediction["home_logo"] = teams.get("home", {}).get("logo")
            prediction["away_logo"] = teams.get("away", {}).get("logo")
            prediction["goals"] = {
                "home": goals.get("home"),
                "away": goals.get("away"),
            }

            predictions.append(prediction)

        except Exception as e:
            print("LIVE PREDICTION ERROR:", e)
            continue

    return predictions