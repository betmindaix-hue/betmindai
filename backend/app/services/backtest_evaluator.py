from typing import List, Dict, Any


class BacktestEvaluator:

    @staticmethod
    def evaluate(predictions: List[Dict[str, Any]]) -> Dict[str, Any]:
        total = len(predictions)

        if total == 0:
            return BacktestEvaluator._empty()

        wins = 0
        total_profit = 0.0
        total_clv = 0.0

        confidence_buckets = {
            "low": {"total": 0, "wins": 0},
            "medium": {"total": 0, "wins": 0},
            "high": {"total": 0, "wins": 0},
        }

        for p in predictions:
            predicted = p.get("prediction_text")
            actual = p.get("actual_result")
            odds = p.get("odds") or {}
            prob = p.get("probabilities") or {}
            clv = float(p.get("clv", 0))

            if not predicted or not actual:
                continue

            confidence = float(p.get("confidence_score", 0))
            bucket = BacktestEvaluator._bucket(confidence)

            confidence_buckets[bucket]["total"] += 1

            if predicted == actual:
                wins += 1
                confidence_buckets[bucket]["wins"] += 1

                odd = odds.get(predicted, 2.0)
                total_profit += float(odd) - 1
            else:
                total_profit -= 1

            total_clv += clv

        win_rate = (wins / total) * 100 if total > 0 else 0

        return {
            "total_bets": total,
            "wins": wins,
            "win_rate": round(win_rate, 2),
            "profit": round(total_profit, 2),
            "avg_clv": round(total_clv / total, 4) if total > 0 else 0,
            "confidence_analysis": BacktestEvaluator._confidence_stats(confidence_buckets),
        }

    @staticmethod
    def _bucket(conf: float) -> str:
        if conf >= 75:
            return "high"
        if conf >= 60:
            return "medium"
        return "low"

    @staticmethod
    def _confidence_stats(buckets):
        result = {}

        for k, v in buckets.items():
            total = v["total"]
            wins = v["wins"]

            result[k] = {
                "total": total,
                "win_rate": round((wins / total) * 100, 2) if total > 0 else 0,
            }

        return result

    @staticmethod
    def _empty():
        return {
            "total_bets": 0,
            "wins": 0,
            "win_rate": 0,
            "profit": 0,
            "avg_clv": 0,
            "confidence_analysis": {},
        }