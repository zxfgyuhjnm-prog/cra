from unittest import TestCase

from mission2.strategies.point_strategy import DefaultPointStrategy


class TestDefaultPointStrategy(TestCase):
    def setUp(self):
        self.strategy = DefaultPointStrategy()

    def test_calculate_days(self):
        self.assertEqual(self.strategy.get_points_day("monday"), 1)
        self.assertEqual(self.strategy.get_points_day("tuesday"), 1)
        self.assertEqual(self.strategy.get_points_day("wednesday"), 3)
        self.assertEqual(self.strategy.get_points_day("thursday"), 1)
        self.assertEqual(self.strategy.get_points_day("friday"), 1)
        self.assertEqual(self.strategy.get_points_day("saturday"), 2)
        self.assertEqual(self.strategy.get_points_day("sunday"), 2)
