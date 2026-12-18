from typing import TYPE_CHECKING
from ..action_base import Action
if TYPE_CHECKING:
    from src.contestants import Contestant

class Attack(Action):
    def __init__(self, attacker: Contestant, defender: Contestant):
        super().__init__(attacker)
        self.defender = defender
        self.duration = 3

    def on_tick(self):
        pass

    def on_end(self):
        self.defender.reduce_health(self.rng.randint(1, 100))

    