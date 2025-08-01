from abc import ABC, abstractmethod


class RemoveStrategy(ABC):
    @abstractmethod
    def is_removed(self, counts: dict, grade: str) -> bool:
        pass


class DefaultRemoveStrategy(RemoveStrategy):
    def is_removed(self, counts: dict, grade: str) -> bool:
        if grade == "NORMAL":
            if counts["wednesday"] + counts["saturday"] + counts["sunday"] == 0:
                return True
        return False
