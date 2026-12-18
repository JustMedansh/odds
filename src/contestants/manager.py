class ContestantManager:
    """Manages contestants"""
    def __init__(self, contestants):
        self.contestants = contestants

    @property
    def living(self):
        return [c for c in self.contestants if c.alive]

    @property
    def eliminated(self):
        return [c for c in self.contestants if not c.alive]

    @property
    def count(self):
        return len(self.living)