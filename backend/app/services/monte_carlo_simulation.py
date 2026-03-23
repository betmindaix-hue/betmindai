import random
from typing import Dict


class MonteCarloSimulation:

    @staticmethod
    def simulate_match(home_xg: float, away_xg: float, simulations: int = 10000) -> Dict:

        home_wins = 0
        draws = 0
        away_wins = 0

        over_25 = 0
        under_25 = 0

        for _ in range(simulations):

            home_goals = random.poisson(home_xg) if hasattr(random, "poisson") else int(home_xg + random.random())
            away_goals = random.poisson(away_xg) if hasattr(random, "poisson") else int(away_xg + random.random())

            if home_goals > away_goals:
                home_wins += 1
            elif home_goals < away_goals:
                away_wins += 1
            else:
                draws += 1

            if (home_goals + away_goals) > 2:
                over_25 += 1
            else:
                under_25 += 1

        return {
            "home_win": round(home_wins / simulations, 3),
            "draw": round(draws / simulations, 3),
            "away_win": round(away_wins / simulations, 3),
            "over_2_5": round(over_25 / simulations, 3),
            "under_2_5": round(under_25 / simulations, 3),
        }