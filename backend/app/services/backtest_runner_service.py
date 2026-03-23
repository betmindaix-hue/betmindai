import pandas as pd
from typing import List, Dict

from app.services.ai_prediction_engine import AIPredictionEngine


class BacktestRunnerService:

    @staticmethod
    def run(df: pd.DataFrame) -> List[Dict]:
        engine = AIPredictionEngine()

        results = []

        for _, row in df.iterrows():
            try:
                match_data = {
                    "home_team": row["home_team"],
                    "away_team": row["away_team"],
                    "features": {},
                }

                odds = {
                    "home_win": row.get("odd_home_win"),
                    "draw": row.get("odd_draw"),
                    "away_win": row.get("odd_away_win"),
                }

                pred = engine.predict(match_data, odds)

                pred["actual_result"] = row.get("result")

                results.append(pred)

            except Exception as e:
                print("Runner error:", e)

        return results