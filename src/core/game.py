from src.contestants import random_contestant
from src.map.world_map import WorldMap
import time
import random

class Game:
    """Orchestrates an ODDS simulation."""

    def __init__(self, contestants = None, world_map = None):
        self.contestants = contestants if contestants is not None else random_contestant(10)
        self.world_map = world_map if world_map is not None else WorldMap()

        self.running = False
        self.tick_count = 0

    def start(self):
        """Start the simulation."""
        self.running = True
        return self.run()

    def run(self):
        """Keep the simulation running on a tick-by-tick basis"""
        print(self.contestants)
        while self.running:
            time.sleep(0.5)
            if self.tick():
                self.end()

    def tick(self):
        """Advance the simulation by one tick."""
        if not self.running:
            return False

        self.tick_count += 1

        player = random.choice(self.contestants)
        print(player, player.get_decision())
        player.kill()

        if not True: # TERMINATION CONDITION
            return True
        return False

    def end(self):
        """End the simulation."""
        self.running = False
