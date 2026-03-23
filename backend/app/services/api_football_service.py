import httpx
from typing import Dict, Any, List
import json

from app.config import settings
from app.services.cache_service import CacheService
from app.services.odds_movement_tracker import OddsMovementTracker
from app.services.odds_aggregator import OddsAggregator


API_URL = "https://v3.football.api-sports.io"

# global http client (connection reuse)
client = httpx.AsyncClient(timeout=30)


class ApiFootballService:
    def __init__(self):
        if not settings.API_FOOTBALL_KEY:
            raise RuntimeError("API_FOOTBALL_KEY is not configured")

        self.headers = {
            "x-apisports-key": settings.API_FOOTBALL_KEY
        }

    async def _get(self, endpoint: str, params: Dict[str, Any] = None):
        params = params or {}

        cache_key = f"{endpoint}:{json.dumps(params, sort_keys=True)}"

        cached = CacheService.get(cache_key)
        if cached:
            return cached

        response = await client.get(
            f"{API_URL}/{endpoint}",
            headers=self.headers,
            params=params
        )

        response.raise_for_status()

        data = response.json()
        CacheService.set(cache_key, data)

        return data

    async def get_today_matches(self) -> List[Dict[str, Any]]:
        data = await self._get(
            "fixtures",
            {"date": "today"}
        )
        return data.get("response", [])

    async def get_live_matches(self) -> List[Dict[str, Any]]:
        data = await self._get(
            "fixtures",
            {"live": "all"}
        )
        return data.get("response", [])

    async def get_match(self, fixture_id: int) -> Dict[str, Any]:
        data = await self._get(
            "fixtures",
            {"id": fixture_id}
        )

        items = data.get("response", [])
        return items[0] if items else {}

    async def get_match_odds(self, fixture_id: int) -> Dict[str, float]:
        data = await self._get(
            "odds",
            {"fixture": fixture_id}
        )

        response = data.get("response", [])
        bookmakers = []

        try:
            for bookmaker in response[0]["bookmakers"]:
                book_odds = {}

                for bet in bookmaker["bets"]:
                    if bet["name"] == "Match Winner":
                        for value in bet["values"]:
                            if value["value"] == "Home":
                                book_odds["home_win"] = float(value["odd"])

                            if value["value"] == "Draw":
                                book_odds["draw"] = float(value["odd"])

                            if value["value"] == "Away":
                                book_odds["away_win"] = float(value["odd"])

                bookmakers.append({
                    "name": bookmaker["name"],
                    "odds": book_odds
                })

            best_odds = OddsAggregator.best_odds(bookmakers)

            if best_odds:
                OddsMovementTracker.add_snapshot(
                    fixture_id,
                    best_odds
                )

            return best_odds

        except Exception:
            return {}

    async def get_finished_matches(self) -> List[Dict[str, Any]]:
        data = await self._get(
            "fixtures",
            {"status": "FT"}
        )
        return data.get("response", [])

    async def get_fixtures_by_date_range(
        self,
        from_date: str,
        to_date: str,
    ) -> List[Dict[str, Any]]:
        data = await self._get(
            "fixtures",
            {
                "from": from_date,
                "to": to_date,
            }
        )
        return data.get("response", [])

    async def check_finished_matches(self) -> Dict[str, Any]:
        """
        Worker uyumluluğu için wrapper method.
        """
        matches = await self.get_finished_matches()

        return {
            "finished": len(matches),
            "matches": matches,
        }