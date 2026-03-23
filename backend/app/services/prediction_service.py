from typing import Dict, Any, List

from app.services.feature_builder import FeatureBuilder
from app.services.ai_prediction_engine import AIPredictionEngine
from app.services.bet_sizing_service import BetSizingService
from app.services.bankroll_strategy_service import BankrollStrategyService


class PredictionService:

    @staticmethod
    def generate_prediction(
        match_data: Dict[str, Any],
        user_profile: Dict[str, Any] = None
    ) -> Dict[str, Any]:

        try:
            odds = match_data.get("odds") or {}

            features = FeatureBuilder.build_features(match_data)

            engine_input = {
                **match_data,
                "features": features,
            }

            engine = AIPredictionEngine()
            ai_result = engine.predict(engine_input, odds)

            probabilities = ai_result.get("probabilities") or {}

            bankroll = 1000.0
            max_risk = 0.03

            if user_profile:
                bankroll = BankrollStrategyService.get_bankroll(user_profile)
                max_risk = BankrollStrategyService.get_max_risk_percentage(user_profile)

            recommendations = []

            for market in ["home_win", "draw", "away_win"]:
                odd = odds.get(market)
                prob = probabilities.get(market)

                if not odd or prob is None:
                    continue

                implied = 1 / float(odd)
                edge = float(prob) - implied

                if edge > 0.03:
                    stake = BetSizingService.calculate_stake(
                        bankroll=bankroll,
                        probability=float(prob),
                        odds=float(odd),
                        max_risk=max_risk
                    )

                    recommendations.append({
                        "market": market,
                        "probability": round(float(prob), 4),
                        "odds": round(float(odd), 3),
                        "stake": round(float(stake), 2),
                        "edge": round(float(edge), 4),
                        "confidence": int(ai_result.get("confidence_score", 0) or 0),
                    })

            recommendations.sort(
                key=lambda x: float(x.get("edge", 0) or 0),
                reverse=True,
            )

            return PredictionService._format_response(
                result={
                    "prediction_text": ai_result.get("prediction_text", ""),
                    "confidence_score": int(ai_result.get("confidence_score", 0) or 0),
                    "risk_level": ai_result.get("risk_level", "medium"),
                    "probabilities": probabilities,
                    "odds": odds,
                    "bet_recommendations": recommendations,
                },
                match=match_data,
            )

        except Exception as e:
            return PredictionService._format_response(
                result={
                    "prediction_text": "error",
                    "confidence_score": 0,
                    "risk_level": "unknown",
                    "probabilities": {},
                    "odds": match_data.get("odds") or {},
                    "bet_recommendations": [],
                    "error": str(e),
                },
                match=match_data,
            )

    @staticmethod
    def _format_response(result: Dict[str, Any], match: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "fixture_id": int(match.get("fixture_id") or 0),
            "home_team": str(match.get("home_team") or ""),
            "away_team": str(match.get("away_team") or ""),
            "prediction": {
                "prediction_text": str(result.get("prediction_text") or ""),
                "confidence_score": int(result.get("confidence_score", 0) or 0),
                "risk_level": str(result.get("risk_level") or "medium"),
            },
            "probabilities": result.get("probabilities") or {},
            "odds": result.get("odds") or {},
            "bet_recommendations": result.get("bet_recommendations") or [],
        }

    @staticmethod
    def build_daily_predictions(matches, premium, free_limit):
        if premium:
            return matches
        return matches[:free_limit]

    @staticmethod
    def build_value_bets(predictions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        value_bets = []

        for item in predictions:
            if not isinstance(item, dict):
                continue

            recommendations = item.get("bet_recommendations") or []
            if not recommendations:
                continue

            best_edge = max(
                [float(rec.get("edge", 0) or 0) for rec in recommendations if isinstance(rec, dict)],
                default=0.0,
            )

            if best_edge > 0.03:
                value_bets.append(item)

        value_bets.sort(
            key=lambda x: int(
                ((x.get("prediction") or {}).get("confidence_score", 0)) or 0
            ),
            reverse=True,
        )

        return value_bets