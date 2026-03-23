from typing import Dict, List


class DynamicKellyEngine:

    def __init__(self, kelly_fraction: float = 0.5):
        """
        kelly_fraction = fractional Kelly (0.5 = half Kelly)
        """
        self.kelly_fraction = kelly_fraction

    def calculate_kelly(self, probability: float, odd: float) -> float:

        b = odd - 1
        p = probability
        q = 1 - p

        if b <= 0:
            return 0

        kelly = (b * p - q) / b

        return max(kelly, 0)

    def calculate_stake(
        self,
        bankroll: float,
        probability: float,
        odd: float
    ) -> float:

        kelly = self.calculate_kelly(probability, odd)

        fractional_kelly = kelly * self.kelly_fraction

        stake = bankroll * fractional_kelly

        return max(round(stake, 2), 0)

    def optimize_bets(
        self,
        bankroll: float,
        value_bets: List[Dict]
    ) -> List[Dict]:

        optimized = []

        for bet in value_bets:

            probability = bet.get("model_probability", 0)
            odd = bet.get("odd", 0)

            stake = self.calculate_stake(
                bankroll,
                probability,
                odd
            )

            bet["recommended_stake"] = stake

            optimized.append(bet)

        return optimized