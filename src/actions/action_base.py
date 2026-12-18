from __future__ import annotations
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from src.contestants import Contestant

class Action:
    def __init__(self, caller: Contestant):
        self.caller = caller
        self.rng = caller.rng
        
        self.running = False
        self.started = False
        self.ticks = 0
        self.duration = None # none = no set duration

    def start(self):
        """Start the action"""
        if self.started:
            raise ValueError("Can't start action twice")
        
        self.running = True
        self.started = True

    def on_tick(self):
        """Called every tick"""
        raise NotImplementedError

    def tick(self):
        """Represent a single tick of the action"""
        if not self.running:
            return
        
        if self.duration is not None and self.duration <= self.ticks:
            self.end()
            return

        self.on_tick()
        self.ticks += 1

    def end(self):
        """End the current action"""
        if self.running:
            self.running = False
            self.on_end()

    def on_end(self):
        """Called when action ends"""
        pass

    def interrupt(self):
        """Interrupt (stop) the current action"""
        if self.running:
            self.running = False
            self.on_interrupt()

    def on_interrupt(self):
        """Called when an action is interrupted"""
        pass


        