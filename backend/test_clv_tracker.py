import unittest
from app.services.clv_tracker import CLVTracker

class TestCLVTracker(unittest.TestCase):
    def test_calculate_valid_inputs(self):
        # 0.5 - (1 / 2.0) = 0.5 - 0.5 = 0.0
        self.assertEqual(CLVTracker.calculate(0.5, 2.0), 0.0)

        # 0.6 - (1 / 2.0) = 0.6 - 0.5 = 0.1
        self.assertEqual(CLVTracker.calculate(0.6, 2.0), 0.1)

    def test_calculate_invalid_odds(self):
        # Odds of 0 will raise ZeroDivisionError
        self.assertEqual(CLVTracker.calculate(0.5, 0), 0.0)

        # Odds that can't be cast to float will raise ValueError
        self.assertEqual(CLVTracker.calculate(0.5, "invalid"), 0.0)

    def test_calculate_invalid_probability(self):
        # Probability that doesn't support subtraction with float will raise TypeError
        self.assertEqual(CLVTracker.calculate("invalid", 2.0), 0.0)

if __name__ == "__main__":
    unittest.main()
