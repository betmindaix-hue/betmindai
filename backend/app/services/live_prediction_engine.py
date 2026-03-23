from typing import Dict, Any

from app.services.ai_prediction_engine import AIPredictionEngine
from app.services.feature_builder import FeatureBuilder


class LivePredictionEngine:

    def __init__(self):
        self.engine = AIPredictionEngine()

    def predict_live(
        self,
        match_data: Dict[str, Any],
        odds: Dict[str, float]
    ) -> Dict[str, Any]:

        minute = self._to_float(match_data.get("minute"), 0.0)

        home_attacks = self._to_float(match_data.get("home_attacks"), 0.0)
        away_attacks = self._to_float(match_data.get("away_attacks"), 0.0)

        home_dangerous = self._to_float(
            match_data.get("home_dangerous_attacks"),
            0.0,
        )
        away_dangerous = self._to_float(
            match_data.get("away_dangerous_attacks"),
            0.0,
        )

        tempo_factor = 1 + ((home_attacks + away_attacks) / 100.0)

        total_dangerous = max((home_dangerous + away_dangerous), 1.0)
        home_pressure = home_dangerous / total_dangerous
        away_pressure = away_dangerous / total_dangerous

        base_match_data = {
            "fixture_id": match_data.get("fixture_id"),
            "home_team": match_data.get("home_team"),
            "away_team": match_data.get("away_team"),
            "home_stats": match_data.get("home_stats", {}),
            "away_stats": match_data.get("away_stats", {}),
            "home_lineup": match_data.get("home_lineup", []),
            "away_lineup": match_data.get("away_lineup", []),
            "home_shots": match_data.get("home_shots", []),
            "away_shots": match_data.get("away_shots", []),
            "home_elo": match_data.get("home_elo", 1500),
            "away_elo": match_data.get("away_elo", 1500),
            "form_diff": match_data.get("form_diff", 0),
        }

        features = FeatureBuilder.build_features(base_match_data) or {}

        features["home_attack_strength"] = (
            self._to_float(features.get("home_attack_strength"), 1.0)
            * tempo_factor
            * (1 + home_pressure)
        )

        features["away_attack_strength"] = (
            self._to_float(features.get("away_attack_strength"), 1.0)
            * tempo_factor
            * (1 + away_pressure)
        )

        features["form_diff"] = self._to_float(
            features.get("form_diff"),
            self._to_float(base_match_data.get("form_diff"), 0.0),
        )

        if minute > 60:
            features["form_diff"] *= 1.2

        engine_input = {
            **base_match_data,
            "minute": minute,
            "odds": odds or {},
            "features": features,
        }

        result = self.engine.predict(engine_input, odds or {})

        return {
            **result,
            "fixture_id": match_data.get("fixture_id"),
            "home_team": match_data.get("home_team"),
            "away_team": match_data.get("away_team"),
            "minute": int(minute),
        }

    @staticmethod
    def _to_float(value: Any, default: float = 0.0) -> float:
        if value is None:
            return default
        if isinstance(value, (int, float)):
            return float(value)
        try:
            return float(str(value))
        except Exception:
            return default