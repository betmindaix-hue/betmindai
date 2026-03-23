from app.core.logger import logger

class CLVTracker:

    @staticmethod
    def calculate(probability, odds):
        try:
            implied = 1 / float(odds)
            return round(probability - implied, 4)
        except (ValueError, TypeError, ZeroDivisionError) as e:
            logger.error(f"CLV calculation error: {e} | probability: {probability}, odds: {odds}")
            return 0.0
