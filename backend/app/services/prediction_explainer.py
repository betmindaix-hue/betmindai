from typing import Dict, Any, List


class PredictionExplainer:

    @staticmethod
    def explain(
        prediction: Dict[str, Any],
        features: Dict[str, float],
        intelligence: Dict[str, Any] | None = None
    ) -> Dict[str, Any]:

        reasons: List[str] = []

        home_xg = features.get("home_xg", 0)
        away_xg = features.get("away_xg", 0)

        if home_xg > away_xg:
            reasons.append("+ Higher expected goals for home team")
        elif away_xg > home_xg:
            reasons.append("+ Higher expected goals for away team")

        elo_home = features.get("elo_home_strength", 0)
        elo_away = features.get("elo_away_strength", 0)

        if elo_home > elo_away:
            reasons.append("+ Elo rating advantage (home)")
        elif elo_away > elo_home:
            reasons.append("+ Elo rating advantage (away)")

        form = features.get("form_difference", 0)

        if form > 0:
            reasons.append("+ Home team better recent form")
        elif form < 0:
            reasons.append("+ Away team better recent form")

        home_attack = features.get("home_attack_strength", 0)
        away_attack = features.get("away_attack_strength", 0)

        if home_attack > away_attack:
            reasons.append("+ Home attack stronger")
        elif away_attack > home_attack:
            reasons.append("+ Away attack stronger")

        if intelligence:

            home_injury = intelligence.get("home_injury_impact", 0)
            away_injury = intelligence.get("away_injury_impact", 0)

            if home_injury > away_injury:
                reasons.append("- Home team injury impact higher")
            elif away_injury > home_injury:
                reasons.append("- Away team injury impact higher")

            adjustment = intelligence.get("market_confidence_adjustment", 0)

            if adjustment < 0:
                reasons.append("- Market movement against prediction")
            elif adjustment > 0:
                reasons.append("+ Market movement supports prediction")

        confidence = prediction.get("confidence_score", 0)

        if confidence >= 75:
            confidence_text = "High confidence"
        elif confidence >= 60:
            confidence_text = "Medium confidence"
        else:
            confidence_text = "Low confidence"

        return {
            "prediction": prediction.get("prediction_text"),
            "confidence": confidence,
            "confidence_level": confidence_text,
            "reasons": reasons
        }