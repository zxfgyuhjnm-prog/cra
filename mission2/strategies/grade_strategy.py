from abc import ABC, abstractmethod


class GradeStrategy(ABC):
    @abstractmethod
    def grade(self, point: int) -> str:
        pass


class DefaultGradeStrategy(GradeStrategy):
    def grade(self, point: int) -> str:
        if point >= 50:
            return "GOLD"
        if point >= 30:
            return "SILVER"
        return "NORMAL"
