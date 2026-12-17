from dataclasses import dataclass
# from actions import Attack, Defend, Move, Rest
from typing import TYPE_CHECKING
import random

if TYPE_CHECKING:
    from src.contestants import Contestant

@dataclass
class Values:
    ATTACK: float
    DEFEND: float
    MOVE: float
    REST: float

    def gather_values(self):
        return [t for t in self.__dataclass_fields__]

    def get_decision(self):
        return random.choice(self.gather_values())

class DecisionModule:
    def __init__(self, contestant: Contestant):
        self.contestant = contestant

    def get_decision(self) -> Values:
        return Values(
            ATTACK=self._score_attack(),
            DEFEND=self._score_defend(),
            MOVE=self._score_move(),
            REST=self._score_rest()
        ).get_decision()

    def _score_attack(self) -> float:
        return random.random()

    def _score_defend(self) -> float:
        return random.random()

    def _score_move(self) -> float:
        return random.random()

    def _score_rest(self) -> float:
        return random.random()