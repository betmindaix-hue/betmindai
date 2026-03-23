from typing import List, Dict, Any

from app.services.ai_prediction_engine import AIPredictionEngine
from app.services.value_bet_engine import ValueBetEngine
from app.services.portfolio_optimizer import PortfolioOptimizer
from app.services.clv_tracker import CLVTracker


class BacktestEngine:

    def __init__(self):

        self.engine = AIPredictionEngine()

    def run_backtest(
        self,
        matches: List[Dict[str, Any]],
        bankroll: float = 1000
    ) -> Dict[str, Any]:

        bets = []

        for match in matches:

            features = match.get("features", {})
            odds = match.get("odds", {})
            result = match.get("result")

            prediction = self.engine.predict(features, odds)

            probabilities = prediction.get("probabilities", {})

            value_bets = ValueBetEngine.scan_markets(
                probabilities,
                odds
            )

            portfolio = PortfolioOptimizer.optimize_portfolio(
                value_bets,
                bankroll
            )

            for bet in portfolio["bets"]:

                market = bet["market"]

                closing_odds = match.get("closing_odds", {})

                bet_with_clv = CLVTracker.attach_clv_to_bet(
                    bet,
                    closing_odds
                )

                bet_with_clv["result"] = (
                    "win" if market == result else "loss"
                )

                bets.append(bet_with_clv)

        return self._calculate_metrics(bets)

    def _calculate_metrics(self, bets: List[Dict[str, Any]]) -> Dict[str, Any]:

        total_stake = 0
        total_profit = 0
        wins = 0
        losses = 0

        for bet in bets:

            stake = bet.get("stake", 0)
            odd = bet.get("odd", 0)
            result = bet.get("result")

            total_stake += stake

            if result == "win":

                profit = stake * (odd - 1)

                total_profit += profit
                wins += 1

            else:

                total_profit -= stake
                losses += 1

        bet_count = len(bets)

        hit_rate = wins / bet_count if bet_count else 0

        roi = total_profit / total_stake if total_stake else 0

        return {

            "bet_count": bet_count,

            "wins": wins,

            "losses": losses,

            "hit_rate": round(hit_rate, 4),

            "roi": round(roi, 4),

            "total_profit": round(total_profit, 2),

            "total_staked": round(total_stake, 2)
        }