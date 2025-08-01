from abc import ABC, abstractmethod


class PointStrategy(ABC):
    @abstractmethod
    def get_points_day(self, day: str) -> int:
        pass


class DefaultPointStrategy(PointStrategy):
    def get_points_day(self, day: str) -> int:
        if day in ["wednesday"]:
            return 3
        if day in ["saturday", "sunday"]:
            return 2
        return 1
