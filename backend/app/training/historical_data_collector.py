import httpx
from typing import List, Dict, Any

from app.config import settings


API_URL = "https://v3.football.api-sports.io"


class HistoricalDataCollector:

    def __init__(self):

        self.headers = {
            "x-apisports-key": settings.API_FOOTBALL_KEY
        }

    async def get_season_matches(self, league_id: int, season: int) -> List[Dict[str, Any]]:

        async with httpx.AsyncClient(timeout=60) as client:

            response = await client.get(
                f"{API_URL}/fixtures",
                headers=self.headers,
                params={
                    "league": league_id,
                    "season": season
                }
            )

            response.raise_for_status()

            data = response.json()

            return data.get("response", [])

    async def collect_multiple_seasons(
        self,
        league_id: int,
        seasons: List[int]
    ) -> List[Dict[str, Any]]:

        dataset = []

        for season in seasons:

            matches = await self.get_season_matches(league_id, season)

            dataset.extend(matches)

        return dataset