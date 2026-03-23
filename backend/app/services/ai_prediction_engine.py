from typing import Dict, Any

from app.services.poisson_model import PoissonModel
from app.services.model_loader import ModelLoader
from app.services.graph_model_service import GraphModelService
from app.services.ensemble_service import EnsembleService
from app.services.calibration_service import CalibrationService
from app.services.clv_tracker import CLVTracker
from app.services.feature_spec_service import FeatureSpecService


class AIPredictionEngine:

    def __init__(self):
        self.poisson = PoissonModel()
        self.model = ModelLoader.load_model()

    def predict(self, match_data: Dict[str, Any], odds=None):
        home = match_data.get("home_team")
        away = match_data.get("away_team")
        raw_features = match_data.get("features") or {}

        if not home or not away:
            return self._fallback()

        try:
            features = FeatureSpecService.normalize(raw_features)
            feature_vector = FeatureSpecService.to_vector(features)

            poisson_probs = self.poisson.predict(home, away)

            model_probs = {
                "home_win": 0.3333,
                "draw": 0.3333,
                "away_win": 0.3333,
            }

            if self.model:
                try:
                    pred = self.model.predict_proba([feature_vector])[0]

                    model_probs = {
                        "home_win": float(pred[2]),
                        "draw": float(pred[1]),
                        "away_win": float(pred[0]),
                    }
                except Exception as e:
                    print("Model inference error:", e)

            graph_probs = GraphModelService.predict(features)

            final_probs = EnsembleService.combine(
                model_probs=model_probs,
                poisson_probs=poisson_probs,
                graph_probs=graph_probs,
            )

            final_probs = CalibrationService.calibrate(final_probs)
            final_probs = EnsembleService.normalize(final_probs)

            best = EnsembleService.top_outcome(final_probs)
            confidence = EnsembleService.confidence_score(final_probs)

            clv = 0.0
            if odds:
                try:
                    odd = odds.get(best)
                    if odd:
                        clv = CLVTracker.calculate(
                            probability=final_probs[best],
                            odds=odd,
                        )
                except Exception:
                    pass

            return {
                "prediction_text": best,
                "confidence_score": confidence,
                "risk_level": self._risk_from_confidence(confidence),
                "probabilities": final_probs,
                "model_version": ModelLoader.get_version(),
                "clv": clv,
            }

        except Exception as e:
            print("AI prediction engine error:", e)
            return self._fallback()

    def _risk_from_confidence(self, confidence: int) -> str:
        if confidence >= 75:
            return "low"
        if confidence >= 60:
            return "medium"
        return "high"

    def _fallback(self):
        return {
            "prediction_text": None,
            "confidence_score": 0,
            "risk_level": "unknown",
            "probabilities": None,
            "model_version": "fallback",
            "clv": 0.0,
        }