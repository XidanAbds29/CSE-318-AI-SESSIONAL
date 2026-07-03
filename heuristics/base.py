# heuristics package
from abc import ABC, abstractmethod

class Heuristic(ABC):

    @abstractmethod
    def calculate(self, board):
        pass
