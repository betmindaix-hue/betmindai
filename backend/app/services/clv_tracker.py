from app.core.logger import logger


class CLVTracker:

    @staticmethod
    def calculate(probability, odds):
        try:
            implied = 1 / float(odds)
            return round(probability - implied, 4)
        except (ZeroDivisionError, ValueError, TypeError):
            return 0.0
        except Exception as e:
            logger.error(f"Unexpected error in CLV calculation: {e}")
            return 0.0