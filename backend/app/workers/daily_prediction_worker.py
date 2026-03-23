import asyncio
from datetime import datetime, timezone, date
from typing import List, Dict, Any

from app.services.api_football_service import ApiFootballService
from app.services.prediction_service import PredictionService
from app.services.coupon_builder import CouponBuilder


class DailyPredictionWorker:
    def __init__(self):
        self.api = ApiFootballService()
        self.coupon_builder = CouponBuilder()
        self.last_run_date = None

    async def _build_real_predictions(self) -> List[Dict[str, Any]]:
        try:
            matches = await self.api.get_today_matches()
        except Exception as e:
            print("DailyPredictionWorker get_today_matches error:", e)
            return []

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
                    odds = await self.api.get_match_odds(fixture_id)
                except Exception as odds_error:
                    print(
                        f"DailyPredictionWorker odds error for fixture "
                        f"{fixture_id}: {odds_error}"
                    )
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
                print("DailyPredictionWorker match prediction error:", e)

        predictions.sort(
            key=lambda item: float(item.get("confidence_score", 0) or 0),
            reverse=True,
        )

        return predictions

    async def run_daily_predictions(self):
        print("Starting daily prediction worker")

        predictions = await self._build_real_predictions()

        if not predictions:
            print("No daily predictions generated")
            return

        try:
            coupon = self.coupon_builder.build_coupon(predictions)
            print("Daily coupon generated:", coupon)
        except Exception as e:
            print("Coupon generation error:", e)

        print(f"Daily predictions generated: {len(predictions)}")

    async def loop(self):
        while True:
            now = datetime.now(timezone.utc)
            today = date.today()

            try:
                if now.hour == 8 and self.last_run_date != today:
                    await self.run_daily_predictions()
                    self.last_run_date = today

            except Exception as e:
                print("Worker error:", e)

            await asyncio.sleep(300)