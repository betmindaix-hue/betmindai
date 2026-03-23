import math
from typing import Dict


class PoissonModel:

    @staticmethod
    def poisson_probability(lmbda: float, k: int) -> float:
        return (lmbda ** k * math.exp(-lmbda)) / math.factorial(k)

    @staticmethod
    def match_goal_matrix(home_xg: float, away_xg: float, max_goals: int = 6):

        matrix = {}

        for home_goals in range(max_goals + 1):

            for away_goals in range(max_goals + 1):

                prob = (
                    PoissonModel.poisson_probability(home_xg, home_goals)
                    * PoissonModel.poisson_probability(away_xg, away_goals)
                )

                matrix[(home_goals, away_goals)] = prob

        return matrix

    @staticmethod
    def match_outcome_probabilities(home_xg: float, away_xg: float) -> Dict:

        matrix = PoissonModel.match_goal_matrix(home_xg, away_xg)

        home_win = 0
        draw = 0
        away_win = 0

        for (h, a), prob in matrix.items():

            if h > a:
                home_win += prob
            elif h == a:
                draw += prob
            else:
                away_win += prob

        return {
            "home_win": round(home_win, 3),
            "draw": round(draw, 3),
            "away_win": round(away_win, 3),
        }

    @staticmethod
    def over_under_probabilities(home_xg: float, away_xg: float):

        matrix = PoissonModel.match_goal_matrix(home_xg, away_xg)

        over_25 = 0
        under_25 = 0

        for (h, a), prob in matrix.items():

            goals = h + a

            if goals > 2:
                over_25 += prob
            else:
                under_25 += prob

        return {
            "over_2_5": round(over_25, 3),
            "under_2_5": round(under_25, 3),
        }