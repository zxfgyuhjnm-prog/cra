from collections import OrderedDict

players = OrderedDict()
points_of_day = {
    "monday": 1,
    "tuesday": 1,
    "wednesday": 3,
    "thursday": 1,
    "friday": 1,
    "saturday": 2,
    "sunday": 2,
}


def add_attend_info(player, attend_day):
    if attend_day not in points_of_day:
        return

    if player not in players:
        players[player] = {
            "id": len(players) + 1,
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

    player_info = players[player]
    player_info["point"] += points_of_day[attend_day]
    player_info["counts"][attend_day] += 1


def read_file(file_path=None):
    if file_path is None:
        print("파일 정보가 없습니다.")
        return
    try:
        with open(file_path, encoding="utf-8") as f:
            for _ in range(500):
                line = f.readline()
                if not line:
                    break
                parts = line.strip().split()
                if len(parts) == 2:
                    add_attend_info(parts[0], parts[1])
    except FileNotFoundError:
        print("파일을 찾을 수 없습니다.")


def calculate_points():
    for player, player_info in players.items():
        if player_info["counts"]["wednesday"] > 9:
            player_info["point"] += 10
        if player_info["counts"]["saturday"] + player_info["counts"]["sunday"] > 9:
            player_info["point"] += 10
        player_info["grade"] = get_grade(player_info["point"])


def get_grade(point):
    if point >= 50:
        return "GOLD"
    if point >= 30:
        return "SILVER"
    return "NORMAL"


def print_grade_of_players():
    for player, player_info in players.items():
        print(f"NAME : {player}, POINT : {player_info["point"]}, GRADE : {player_info["grade"]}")


def print_removal_players():
    print("\nRemoved player")
    print("==============")
    for player, player_info in players.items():
        if player_info["grade"] == "NORMAL":
            if (
                player_info["counts"]["wednesday"] + player_info["counts"]["saturday"] + player_info["counts"]["sunday"]
                == 0
            ):
                print(player)


def get_grades_from_input():
    read_file("../attendance_weekday_500.txt")
    if len(players) == 0:
        print("참석 정보가 없습니다.")
        return
    calculate_points()
    print_grade_of_players()
    print_removal_players()


if __name__ == "__main__":
    get_grades_from_input()
