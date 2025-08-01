from unittest import TestCase

from mission2.strategies.remove_strategy import DefaultRemoveStrategy


class TestDefaultRemoveStrategy(TestCase):
    def setUp(self):
        self.strategy = DefaultRemoveStrategy()

    def test_is_removed(self):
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
            "monday": 50,
            "tuesday": 1,
            "wednesday": 0,
            "thursday": 1,
            "friday": 1,
            "saturday": 0,
            "sunday": 0,
        }
        self.assertEqual(self.strategy.is_removed(counts1, "NORMAL"), False)
        self.assertEqual(self.strategy.is_removed(counts1, "GOLD"), False)
        self.assertEqual(self.strategy.is_removed(counts2, "GOLD"), False)
        self.assertEqual(self.strategy.is_removed(counts2, "NORMAL"), True)
