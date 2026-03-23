from app.core.logger import logger


class BetSizingService:
    """
    Kelly Criterion tabanlı stake hesaplama
    """

    @staticmethod
    def calculate_kelly(probability: float, odds: float) -> float:
        try:
            b = odds - 1
            p = probability
            q = 1 - p

            kelly = (b * p - q) / b

            return max(kelly, 0.0)
        except ZeroDivisionError:
            return 0.0
        except Exception as e:
            logger.error(f"Unexpected error in calculate_kelly: {e}")
            return 0.0

    @staticmethod
    def calculate_stake(
        bankroll: float,
        probability: float,
        odds: float,
        max_risk: float
    ) -> float:

        kelly_fraction = BetSizingService.calculate_kelly(probability, odds)

        # 🔥 half-kelly (daha güvenli)
        kelly_fraction *= 0.5

        stake = bankroll * kelly_fraction

        # 🔥 risk cap
        max_stake = bankroll * max_risk

        return round(min(stake, max_stake), 2)