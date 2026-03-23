class CLVTracker:

    @staticmethod
    def calculate(probability, odds):
        try:
            implied = 1 / float(odds)
            return round(probability - implied, 4)
        except:
            return 0.0