from src.contestants import ContestantManager, random_contestants
from src.actions import Attack
import random

class Game:
    """Orchestrates the entire simulation"""
    def __init__(self):
        # TODO: take care of dependencies
        self.running = False
        self.rng = random.Random(42) # the meaning of life, the universe, and everything!
        self.contestants = random_contestants(10, self.rng)
        self.contestant_manager = ContestantManager(self.contestants)
        self.ticks = 0

    def start(self):
        """Start the simulation"""
        self.running = True
        self.run()

    def run(self):
        """Run the simulation by calling tick() repeatedly"""
        while self.running:
            self.ticks += 1
            if self.tick():
                self.running = False
                
        self.end()

    def tick(self):
        """Advance the simulation by a tick"""
        unlucky = self.rng.choice(self.contestant_manager.living)
        lucky = self.rng.choice([c for c in self.contestant_manager.living if c != unlucky])
        attack = Attack(lucky, unlucky)
        attack.start()
        attack.tick()
        attack.tick()
        attack.tick()
        attack.tick()
        print(self.ticks, self.contestant_manager.living)
        if len(self.contestant_manager.living) < 2:
            return True

    def end(self):
        """Ends the simulation"""
        # TODO: implement
        return