import os
import pandas as pd

from app.services.ai_prediction_engine import AIPredictionEngine


class ModelEvaluator:

    @staticmethod
    def _get_dataset_path():
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(
            os.path.join(current_dir, "..", "..", "..")
        )

        return os.path.join(
            project_root,
            "backend",
            "data",
            "matches.csv",
        )

    @staticmethod
    def evaluate_new_model():
        print("📊 Yeni model backtest ediliyor...")

        return ModelEvaluator._run_backtest()

    @staticmethod
    def get_current_model_score():
        print("📊 Mevcut model score alınıyor...")

        return ModelEvaluator._run_backtest()

    @staticmethod
    def _run_backtest():
        path = ModelEvaluator._get_dataset_path()

        if not os.path.exists(path):
            print("❌ matches.csv bulunamadı")
            return 0.0

        df = pd.read_csv(path)

        engine = AIPredictionEngine()

        total = 0
        profit = 0.0
        wins = 0

        for _, row in df.iterrows():
            try:
                match_data = {
                    "home_team": row["home_team"],
                    "away_team": row["away_team"],
                    "home_elo": row.get("home_elo", 1500),
                    "away_elo": row.get("away_elo", 1500),
                    "form_diff": row.get("form_diff", 0),
                    "home_xg": row.get("home_xg", 1.2),
                    "away_xg": row.get("away_xg", 1.0),
                    "home_attack_strength": row.get("home_attack_strength", 1.0),
                    "away_attack_strength": row.get("away_attack_strength", 1.0),
                    "home_defense_strength": row.get("home_defense_strength", 1.0),
                    "away_defense_strength": row.get("away_defense_strength", 1.0),
                    "odd_home_win": row.get("odd_home_win", 2.2),
                    "odd_draw": row.get("odd_draw", 3.2),
                    "odd_away_win": row.get("odd_away_win", 3.0),
                    "market_pressure_home": row.get("market_pressure_home", 0),
                    "market_pressure_draw": row.get("market_pressure_draw", 0),
                    "market_pressure_away": row.get("market_pressure_away", 0),
                    "features": {},  # FeatureBuilder zaten içeride
                }

                odds = {
                    "home_win": row.get("odd_home_win", 2.2),
                    "draw": row.get("odd_draw", 3.2),
                    "away_win": row.get("odd_away_win", 3.0),
                }

                result = engine.predict(match_data, odds)

                predicted = result.get("prediction_text")
                actual = row.get("result")

                if not predicted or not actual:
                    continue

                total += 1

                if predicted == actual:
                    wins += 1
                    profit += float(odds.get(predicted, 2.0)) - 1
                else:
                    profit -= 1

            except Exception as e:
                print("Backtest row error:", e)

        if total == 0:
            return 0.0

        roi = profit / total

        print(f"ROI: {roi}, WinRate: {wins}/{total}")

        return round(roi, 4)