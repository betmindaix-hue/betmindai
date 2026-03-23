from typing import Dict, Any, List


class ValueBetEngine:

    MIN_EDGE = 0.03

    @staticmethod
    def scan_markets(
        probabilities: Dict[str, float],
        odds: Dict[str, float]
    ) -> List[Dict[str, Any]]:

        value_bets = []

        for market, model_prob in probabilities.items():

            odd = odds.get(market)

            if not odd or odd <= 1:
                continue

            implied_prob = 1 / odd

            edge = model_prob - implied_prob

            fair_odd = 1 / model_prob if model_prob > 0 else 0

            if edge >= ValueBetEngine.MIN_EDGE:

                value_bets.append({

                    "market": market,

                    "odd": round(odd, 3),

                    "model_probability": round(model_prob, 4),

                    "implied_probability": round(implied_prob, 4),

                    "edge": round(edge, 4),

                    "fair_odd": round(fair_odd, 3),

                })

        value_bets.sort(
            key=lambda x: x["edge"],
            reverse=True
        )

        return value_bets