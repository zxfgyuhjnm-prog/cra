from unittest import TestCase

from mission2.strategies.bonus_point_strategy import DefaultBonusStrategy


class TestDefaultBonusStrategy(TestCase):
    def setUp(self):
        self.strategy = DefaultBonusStrategy()

    def test_get_bonus_points(self):
        counts1 = {
            "monday": 1,
            "tuesday": 1,
            "wednesday": 10,
            "thursday": 1,
            "friday": 1,
            "saturday": 8,
            "sunday": 2,
        }
        counts2 = {
            "monday": 1,
            "tuesday": 1,
            "wednesday": 3,
            "thursday": 1,
            "friday": 1,
            "saturday": 8,
            "sunday": 3,
        }
        self.assertEqual(self.strategy.calculate_bonus_points(counts1, 20), 40)
        self.assertEqual(self.strategy.calculate_bonus_points(counts2, 20), 30)
