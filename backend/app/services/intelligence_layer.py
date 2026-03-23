from typing import Dict, Any, List


class BetMindIntelligenceLayer:

    @staticmethod
    def injury_impact(injuries: List[Dict[str, Any]]) -> float:

        impact = 0.0

        for item in injuries:
            role = str(item.get("role", "")).lower()
            severity = str(item.get("severity", "medium")).lower()

            role_weight = {
                "striker": 0.20,
                "forward": 0.18,
                "midfielder": 0.12,
                "defender": 0.10,
                "goalkeeper": 0.16,
            }.get(role, 0.08)

            severity_weight = {
                "low": 0.5,
                "medium": 1.0,
                "high": 1.5,
            }.get(severity, 1.0)

            impact += role_weight * severity_weight

        return round(impact, 4)

    @staticmethod
    def psychology_score(signals: Dict[str, Any]) -> float:

        morale = float(signals.get("morale", 0.5) or 0.5)
        pressure = float(signals.get("pressure", 0.5) or 0.5)
        motivation = float(signals.get("motivation", 0.5) or 0.5)

        score = (morale * 0.4) + (motivation * 0.4) - (pressure * 0.2)

        return round(score, 4)

    @staticmethod
    def market_confidence_adjustment(
        sharp_side: str | None,
        predicted_side: str,
        signal_strength: str = "weak",
    ) -> float:

        if not sharp_side:
            return 0.0

        base = {
            "weak": 0.01,
            "medium": 0.03,
            "strong": 0.05,
        }.get(signal_strength, 0.01)

        return base if sharp_side == predicted_side else -base

    @staticmethod
    def enrich_prediction_context(payload: Dict[str, Any]) -> Dict[str, Any]:

        home_injuries = payload.get("home_injuries", [])
        away_injuries = payload.get("away_injuries", [])

        home_psychology = payload.get("home_psychology", {})
        away_psychology = payload.get("away_psychology", {})

        sharp_side = payload.get("sharp_side")
        predicted_side = payload.get("predicted_side")
        signal_strength = payload.get("signal_strength", "weak")

        home_injury_impact = BetMindIntelligenceLayer.injury_impact(home_injuries)
        away_injury_impact = BetMindIntelligenceLayer.injury_impact(away_injuries)

        home_psy = BetMindIntelligenceLayer.psychology_score(home_psychology)
        away_psy = BetMindIntelligenceLayer.psychology_score(away_psychology)

        market_adjustment = BetMindIntelligenceLayer.market_confidence_adjustment(
            sharp_side=sharp_side,
            predicted_side=predicted_side,
            signal_strength=signal_strength,
        )

        return {
            "home_injury_impact": home_injury_impact,
            "away_injury_impact": away_injury_impact,
            "home_psychology_score": home_psy,
            "away_psychology_score": away_psy,
            "market_confidence_adjustment": market_adjustment,
        }