from typing import List, Dict, Any


class ModelAccuracyService:

    @staticmethod
    def evaluate_bets(bets: List[Dict[str, Any]]) -> Dict[str, Any]:

        if not bets:
            return {
                "bet_count": 0,
                "wins": 0,
                "losses": 0,
                "hit_rate": 0,
                "roi": 0,
                "avg_odds": 0,
                "avg_clv": 0
            }

        total_staked = 0
        total_profit = 0
        wins = 0
        losses = 0

        odds_sum = 0
        clv_sum = 0
        clv_count = 0

        for bet in bets:

            stake = bet.get("stake", 0)
            odd = bet.get("odd", 0)
            result = bet.get("result")

            total_staked += stake
            odds_sum += odd

            if result == "win":

                profit = stake * (odd - 1)

                total_profit += profit
                wins += 1

            elif result == "loss":

                total_profit -= stake
                losses += 1

            clv = bet.get("clv", {}).get("clv_probability_diff")

            if clv is not None:
                clv_sum += clv
                clv_count += 1

        bet_count = len(bets)

        hit_rate = wins / bet_count if bet_count else 0

        roi = total_profit / total_staked if total_staked else 0

        avg_odds = odds_sum / bet_count if bet_count else 0

        avg_clv = clv_sum / clv_count if clv_count else 0

        return {

            "bet_count": bet_count,

            "wins": wins,

            "losses": losses,

            "hit_rate": round(hit_rate, 4),

            "roi": round(roi, 4),

            "avg_odds": round(avg_odds, 3),

            "avg_clv": round(avg_clv, 5)
        }