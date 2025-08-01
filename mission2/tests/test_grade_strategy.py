from unittest import TestCase

from mission2.strategies.grade_strategy import DefaultGradeStrategy


class TestDefaultGradeStrategy(TestCase):
    def setUp(self):
        self.strategy = DefaultGradeStrategy()

    def test_grade(self):
        self.assertEqual(self.strategy.grade(10), "NORMAL")
        self.assertEqual(self.strategy.grade(33), "SILVER")
        self.assertEqual(self.strategy.grade(80), "GOLD")
