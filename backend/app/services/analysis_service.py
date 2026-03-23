from typing import Dict, Any

from app.services.feature_builder import FeatureBuilder
from app.services.ai_prediction_engine import AIPredictionEngine


class AnalysisService:
    @staticmethod
    def analyze_match(home_team: str, away_team: str) -> Dict[str, Any]:
        try:
            # 🔥 FEATURE LAYER
            match_data = {
                "home_team": home_team,
                "away_team": away_team,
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

            features = FeatureBuilder.build_features(match_data)

            engine_input = {
                **match_data,
                "features": features,
            }

            engine = AIPredictionEngine()

            result = engine.predict(engine_input)

            return {
                "home_team": home_team,
                "away_team": away_team,
                **result,
            }

        except Exception as e:
            return {
                "home_team": home_team,
                "away_team": away_team,
                "prediction_text": "Analiz yapılamadı",
                "confidence_score": 0,
                "risk_level": "unknown",
                "probabilities": None,
                "value_bets": [],
                "reasoning": [str(e)],
            }