from ..action_base import Action

class Rest(Action):
    def on_tick(self):
        self.caller.add_energy(3)