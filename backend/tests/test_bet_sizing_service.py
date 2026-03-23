import unittest
from app.services.bet_sizing_service import BetSizingService

class TestBetSizingService(unittest.TestCase):
    def test_calculate_kelly_happy_path(self):
        # b = odds - 1 = 1
        # p = 0.6, q = 0.4
        # kelly = (1 * 0.6 - 0.4) / 1 = 0.2
        result = BetSizingService.calculate_kelly(0.6, 2.0)
        self.assertAlmostEqual(result, 0.2)

    def test_calculate_kelly_zero_division(self):
        # odds = 1.0 => b = 0 => division by zero
        # should trigger the except block and return 0.0
        result = BetSizingService.calculate_kelly(0.6, 1.0)
        self.assertEqual(result, 0.0)

    def test_calculate_kelly_negative_result(self):
        # b = 1, p = 0.4, q = 0.6
        # kelly = (1 * 0.4 - 0.6) / 1 = -0.2
        # should return max(-0.2, 0.0) = 0.0
        result = BetSizingService.calculate_kelly(0.4, 2.0)
        self.assertEqual(result, 0.0)

    def test_calculate_stake_happy_path(self):
        # bankroll = 1000, prob = 0.6, odds = 2.0, max_risk = 0.1
        # kelly_fraction = 0.2
        # half_kelly = 0.1
        # stake = 1000 * 0.1 = 100
        # max_stake = 1000 * 0.1 = 100
        # min(100, 100) = 100
        result = BetSizingService.calculate_stake(1000.0, 0.6, 2.0, 0.1)
        self.assertEqual(result, 100.0)

    def test_calculate_stake_risk_cap(self):
        # bankroll = 1000, prob = 0.8, odds = 3.0, max_risk = 0.05
        # b = 2, p = 0.8, q = 0.2
        # kelly = (2 * 0.8 - 0.2) / 2 = 1.4 / 2 = 0.7
        # half_kelly = 0.35
        # stake = 1000 * 0.35 = 350
        # max_stake = 1000 * 0.05 = 50
        # min(350, 50) = 50
        result = BetSizingService.calculate_stake(1000.0, 0.8, 3.0, 0.05)
        self.assertEqual(result, 50.0)

    def test_calculate_stake_zero_bankroll(self):
        result = BetSizingService.calculate_stake(0.0, 0.6, 2.0, 0.1)
        self.assertEqual(result, 0.0)

if __name__ == '__main__':
    unittest.main()
