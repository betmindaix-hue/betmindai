from typing import Dict, List


class OddsAggregator:

    @staticmethod
    def best_odds(bookmakers: List[Dict]) -> Dict[str, float]:

        best = {
            "home_win": 0,
            "draw": 0,
            "away_win": 0
        }

        for book in bookmakers:

            odds = book.get("odds", {})

            best["home_win"] = max(best["home_win"], odds.get("home_win", 0))
            best["draw"] = max(best["draw"], odds.get("draw", 0))
            best["away_win"] = max(best["away_win"], odds.get("away_win", 0))

        return best

    @staticmethod
    def average_odds(bookmakers: List[Dict]) -> Dict[str, float]:

        totals = {
            "home_win": 0,
            "draw": 0,
            "away_win": 0
        }

        counts = {
            "home_win": 0,
            "draw": 0,
            "away_win": 0
        }

        for book in bookmakers:

            odds = book.get("odds", {})

            for k in totals:

                if k in odds:

                    totals[k] += odds[k]
                    counts[k] += 1

        averages = {}

        for k in totals:

            if counts[k] == 0:
                averages[k] = 0
            else:
                averages[k] = round(totals[k] / counts[k], 3)

        return averages

    @staticmethod
    def implied_probabilities(odds: Dict[str, float]) -> Dict[str, float]:

        probs = {}

        for k, v in odds.items():

            if v <= 0:
                probs[k] = 0
            else:
                probs[k] = round(1 / v, 4)

        return probs