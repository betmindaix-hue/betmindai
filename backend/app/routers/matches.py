from fastapi import APIRouter
from typing import List, Dict, Any

from app.services.api_football_service import ApiFootballService

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/today")
async def get_today_matches() -> List[Dict[str, Any]]:

    service = ApiFootballService()

    matches = await service.get_today_matches()

    result = []

    for match in matches:

        fixture = match.get("fixture", {})
        teams = match.get("teams", {})
        league = match.get("league", {})

        result.append(
            {
                "fixture_id": fixture.get("id"),
                "date": fixture.get("date"),
                "league": league.get("name"),
                "home_team": teams.get("home", {}).get("name"),
                "away_team": teams.get("away", {}).get("name"),
                "home_logo": teams.get("home", {}).get("logo"),
                "away_logo": teams.get("away", {}).get("logo"),
            }
        )

    return result


@router.get("/{fixture_id}")
async def get_match_detail(fixture_id: int) -> Dict[str, Any]:

    service = ApiFootballService()

    match = await service.get_match(fixture_id)

    fixture = match.get("fixture", {})
    teams = match.get("teams", {})
    league = match.get("league", {})

    return {
        "fixture_id": fixture.get("id"),
        "date": fixture.get("date"),
        "league": league.get("name"),
        "home_team": teams.get("home", {}).get("name"),
        "away_team": teams.get("away", {}).get("name"),
        "home_logo": teams.get("home", {}).get("logo"),
        "away_logo": teams.get("away", {}).get("logo"),
        "status": fixture.get("status", {}).get("short"),
    }