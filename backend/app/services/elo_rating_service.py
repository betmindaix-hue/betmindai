from typing import Dict


class EloRatingService:

    DEFAULT_RATING = 1500
    K_FACTOR = 20


    @staticmethod
    def expected_score(team_rating: float, opponent_rating: float) -> float:

        return 1 / (1 + 10 ** ((opponent_rating - team_rating) / 400))


    @staticmethod
    def update_rating(team_rating: float, opponent_rating: float, result: float) -> float:

        expected = EloRatingService.expected_score(team_rating, opponent_rating)

        new_rating = team_rating + EloRatingService.K_FACTOR * (result - expected)

        return round(new_rating, 2)


    @staticmethod
    def match_strength(home_rating: float, away_rating: float) -> Dict[str, float]:

        home_prob = EloRatingService.expected_score(home_rating, away_rating)
        away_prob = EloRatingService.expected_score(away_rating, home_rating)

        return {
            "home_strength": round(home_prob, 3),
            "away_strength": round(away_prob, 3),
        }