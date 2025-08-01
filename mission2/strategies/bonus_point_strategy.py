from abc import ABC, abstractmethod


class BonusStrategy(ABC):
    @abstractmethod
    def calculate_bonus_points(self, counts: dict, point: int) -> int:
        pass


class DefaultBonusStrategy(BonusStrategy):
    def calculate_bonus_points(self, counts: dict, point: int) -> int:
        if counts["wednesday"] > 9:
            point += 10

        if counts["saturday"] + counts["sunday"] > 9:
            point += 10

        return point
