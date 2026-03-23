import asyncio
from datetime import datetime, timedelta
from typing import Dict, Any

from app.services.api_football_service import ApiFootballService
from app.services.bet_tracking_service import BetTrackingService


CHECK_INTERVAL_SECONDS = 60


def determine_result(prediction_market: str, goals: Dict[str, Any]) -> str:
    """
    prediction_market: home_win / away_win / draw
    goals: {"home": x, "away": y}
    """
    home = goals.get("home") or 0
    away = goals.get("away") or 0

    if home > away:
        actual = "home_win"
    elif away > home:
        actual = "away_win"
    else:
        actual = "draw"

    return "win" if prediction_market == actual else "lose"


async def auto_settle_loop():
    service = ApiFootballService()

    print("Auto-settle worker started")

    while True:
        try:
            print("Checking finished matches...")

            from_date = (datetime.utcnow() - timedelta(days=1)).strftime("%Y-%m-%d")
            to_date = datetime.utcnow().strftime("%Y-%m-%d")

            matches = await service.get_fixtures_by_date_range(from_date, to_date)

            finished = []

            for match in matches:
                status = match.get("fixture", {}).get("status", {}).get("short")
                if status in ["FT", "AET", "PEN"]:
                    finished.append(match)

            print(f"Finished matches found: {len(finished)}")

            for match in finished:
                fixture_id = match.get("fixture", {}).get("id")
                goals = match.get("goals", {})

                for prediction in BetTrackingService.predictions:
                    if (
                        prediction.get("fixture_id") == fixture_id
                        and prediction.get("result") == "pending"
                    ):
                        prediction["result"] = determine_result(
                            prediction.get("market", "unknown"),
                            goals,
                        )

                for bet in BetTrackingService.bets:
                    if (
                        bet.get("fixture_id") == fixture_id
                        and bet.get("result") == "pending"
                    ):
                        bet["result"] = determine_result(
                            bet.get("market", "unknown"),
                            goals,
                        )

            print("Auto-settle cycle complete")

        except Exception as e:
            print("AUTO SETTLE ERROR:", e)

        await asyncio.sleep(CHECK_INTERVAL_SECONDS)


if __name__ == "__main__":
    asyncio.run(auto_settle_loop())