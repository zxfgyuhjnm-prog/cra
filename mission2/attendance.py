from mission2.strategies.bonus_point_strategy import DefaultBonusStrategy
from mission2.strategies.grade_strategy import DefaultGradeStrategy
from mission2.strategies.point_strategy import DefaultPointStrategy
from mission2.strategies.remove_strategy import DefaultRemoveStrategy
from collections import OrderedDict


class AttendanceManager:
    def __init__(self, point_strategy, bonus_strategy, grade_strategy, remove_strategy):
        self.point_strategy = point_strategy
        self.bonus_strategy = bonus_strategy
        self.grade_strategy = grade_strategy
        self.remove_strategy = remove_strategy
        self._players = OrderedDict()

    def read_file(self, file_name=None):
        try:
            with open(file_name, encoding="utf-8") as f:
                for _ in range(500):
                    line = f.readline()
                    if not line:
                        break
                    parts = line.strip().split()
                    if len(parts) == 2:
                        player = self.get_player(parts[0])
                        self.add_attend_info(player, parts[1])
        except FileNotFoundError:
            print("파일을 찾을 수 없습니다.")

    def get_player(self, name: str) -> dict:
        if name not in self._players:
            self._players[name] = {
                "id": len(self._players) + 1,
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
        return self._players[name]

    def add_attend_info(self, player_info: dict, attend_day: str):
        player_info["point"] += self.point_strategy.get_points_day(attend_day)
        player_info["counts"][attend_day] += 1

    def calculate_points(self):
        for player, player_info in self._players.items():
            player_info["point"] = self.bonus_strategy.calculate_bonus_points(
                player_info["counts"], player_info["point"]
            )
            player_info["grade"] = self.grade_strategy.grade(player_info["point"])

    def print_grade_of_players(self):
        for player, player_info in self._players.items():
            print(f"NAME : {player}, POINT : {player_info["point"]}, GRADE : {player_info["grade"]}")

    def print_removal_players(self):
        print("\nRemoved player")
        print("==============")
        for player, player_info in self._players.items():
            if self.remove_strategy.is_removed(player_info["counts"], player_info["grade"]):
                print(player)

    def run(self, file_name=None):
        if file_name is None:
            print("파일 정보가 없습니다.")
            return

        self.read_file(file_name)
        self.calculate_points()
        self.print_grade_of_players()
        self.print_removal_players()


if __name__ == "__main__":
    AttendanceManager(
        DefaultPointStrategy(), DefaultBonusStrategy(), DefaultGradeStrategy(), DefaultRemoveStrategy()
    ).run("../attendance_weekday_500.txt")
