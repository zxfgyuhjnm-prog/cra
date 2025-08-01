import os
from unittest import TestCase
from unittest.mock import patch

from mission2.attendance import AttendanceManager
from mission2.strategies.bonus_point_strategy import DefaultBonusStrategy
from mission2.strategies.grade_strategy import DefaultGradeStrategy
from mission2.strategies.point_strategy import DefaultPointStrategy
from mission2.strategies.remove_strategy import DefaultRemoveStrategy

TEST_FILE = os.path.join(os.path.dirname(__file__), "test.txt")


class TestAttendanceManager(TestCase):
    def setUp(self):
        self.sup = AttendanceManager(
            DefaultPointStrategy(), DefaultBonusStrategy(), DefaultGradeStrategy(), DefaultRemoveStrategy()
        )

    def test_read_file(self):
        self.sup.read_file(TEST_FILE)

        self.assertTrue("Umar" in self.sup._players)
        self.assertEqual(self.sup._players["Umar"]["id"], 1)
        self.assertEqual(self.sup._players["Alice"]["id"], 3)

    @patch("builtins.print")
    def test_read_file_invalid_file(self, mock_print):
        self.sup.read_file("invalid.txt")

        assert mock_print.call_count == 1
        mock_print.assert_any_call("파일을 찾을 수 없습니다.")

    def test_get_player_exist_player(self):
        self.sup._players["test"] = {
            "id": 2,
            "point": 0,
            "counts": {
                "monday": 0,
                "tuesday": 0,
                "wednesday": 0,
                "thursday": 0,
                "friday": 0,
                "saturday": 0,
                "sunday": 0,
            },
            "grade": "",
        }
        player = self.sup.get_player("test")
        self.assertEqual(player["id"], 2)
        self.assertEqual(player["point"], 0)

    def test_get_player_new_player(self):
        player1 = self.sup.get_player("test1")
        player2 = self.sup.get_player("test2")
        self.assertEqual(len(self.sup._players), 2)
        self.assertEqual(player1, self.sup._players["test1"])
        self.assertEqual(player2, self.sup._players["test2"])

    def test_add_attend_info(self):
        player = self.sup.get_player("test1")
        self.sup.add_attend_info(player, "monday")
        self.assertEqual(player["point"], 1)
        self.assertEqual(player["counts"]["monday"], 1)
        self.assertEqual(player["counts"]["sunday"], 0)

    def test_calculate_points(self):
        self.sup.read_file(TEST_FILE)
        self.sup.calculate_points()
        players = self.sup._players
        self.assertEqual(players["Umar"]["point"], 10)
        self.assertEqual(players["Umar"]["counts"]["monday"], 2)
        self.assertEqual(players["Umar"]["counts"]["tuesday"], 1)
        self.assertEqual(players["Umar"]["counts"]["wednesday"], 0)
        self.assertEqual(players["Umar"]["counts"]["thursday"], 0)
        self.assertEqual(players["Umar"]["counts"]["friday"], 1)
        self.assertEqual(players["Umar"]["counts"]["saturday"], 1)
        self.assertEqual(players["Umar"]["counts"]["sunday"], 2)

    @patch("builtins.print")
    def test_print_grade_of_players(self, mock_print):
        self.sup._players["test"] = {
            "id": 2,
            "point": 0,
            "counts": {
                "monday": 0,
                "tuesday": 0,
                "wednesday": 0,
                "thursday": 0,
                "friday": 0,
                "saturday": 0,
                "sunday": 0,
            },
            "grade": "TEST",
        }

        self.sup.print_grade_of_players()

        assert mock_print.call_count == 1
        mock_print.assert_any_call("NAME : test, POINT : 0, GRADE : TEST")

    @patch("builtins.print")
    def test_print_removal_players(self, mock_print):
        self.sup._players["test"] = {
            "id": 2,
            "point": 0,
            "counts": {
                "monday": 0,
                "tuesday": 0,
                "wednesday": 0,
                "thursday": 0,
                "friday": 0,
                "saturday": 0,
                "sunday": 0,
            },
            "grade": "NORMAL",
        }
        self.sup.print_removal_players()

        assert mock_print.call_count == 3
        mock_print.assert_any_call("\nRemoved player")
        mock_print.assert_any_call("==============")
        mock_print.assert_any_call("test")

    @patch("mission2.attendance.AttendanceManager.print_removal_players")
    @patch("mission2.attendance.AttendanceManager.print_grade_of_players")
    @patch("mission2.attendance.AttendanceManager.calculate_points")
    @patch("mission2.attendance.AttendanceManager.read_file")
    def test_run_without_file_path(self, mock_read_file, mock_calculate_points, mock_print_players, mock_removals):
        self.sup.run()

        assert mock_read_file.call_count == 0
        assert mock_calculate_points.call_count == 0
        assert mock_print_players.call_count == 0
        assert mock_removals.call_count == 0

    @patch("mission2.attendance.AttendanceManager.print_removal_players")
    @patch("mission2.attendance.AttendanceManager.print_grade_of_players")
    @patch("mission2.attendance.AttendanceManager.calculate_points")
    @patch("mission2.attendance.AttendanceManager.read_file")
    def test_run(self, mock_read_file, mock_calculate_points, mock_print_players, mock_removals):
        self.sup.run(TEST_FILE)

        assert mock_read_file.call_count == 1
        assert mock_calculate_points.call_count == 1
        assert mock_print_players.call_count == 1
        assert mock_removals.call_count == 1
