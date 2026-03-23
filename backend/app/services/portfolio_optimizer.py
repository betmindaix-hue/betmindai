from typing import List, Dict, Any

from app.services.kelly_service import KellyService


class PortfolioOptimizer:

    MAX_BETS = 5
    MAX_TOTAL_EXPOSURE = 0.25

    @staticmethod
    def optimize_portfolio(
        value_bets: List[Dict[str, Any]],
        bankroll: float
    ) -> Dict[str, Any]:

        if not value_bets:
            return {
                "bets": [],
                "total_stake": 0,
                "expected_edge": 0
            }

        sorted_value_bets = sorted(
            value_bets,
            key=lambda x: float(x.get("edge", 0) or 0),
            reverse=True
        )

        selected = []
        total_stake = 0.0
        expected_edge = 0.0

        for bet in sorted_value_bets:

            if len(selected) >= PortfolioOptimizer.MAX_BETS:
                break

            kelly = KellyService.calculate_from_value_bet(
                model_probability=bet.get("model_probability", 0),
                odd=bet.get("odd", 0),
                bankroll=bankroll
            )

            stake = float(kelly.get("recommended_stake", 0) or 0)

            if stake <= 0:
                continue

            if total_stake + stake > bankroll * PortfolioOptimizer.MAX_TOTAL_EXPOSURE:
                continue

            bet_item = dict(bet)
            bet_item["stake"] = round(stake, 2)
            bet_item["recommended_stake"] = round(stake, 2)
            bet_item["recommended_stake_pct"] = float(
                kelly.get("recommended_stake_pct", 0) or 0
            )
            bet_item["kelly"] = kelly

            selected.append(bet_item)

            total_stake += stake
            expected_edge += float(bet.get("edge", 0) or 0)

        return {
            "bets": selected,
            "bet_count": len(selected),
            "total_stake": round(total_stake, 2),
            "expected_edge": round(expected_edge, 4)
        }

    @staticmethod
    def optimize(
        bankroll: float,
        bets: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Router compatibility method.

        Portfolio router bu method'u çağırıyor:
        PortfolioOptimizer.optimize(bankroll=..., bets=...)

        Gelen veri zaten bahis listesi formatında olabilir.
        Bu yüzden mevcut yapıyı bozmadan optimize_portfolio'ya yönlendiriyoruz.
        """

        result = PortfolioOptimizer.optimize_portfolio(
            value_bets=bets,
            bankroll=bankroll,
        )

        return result.get("bets", [])