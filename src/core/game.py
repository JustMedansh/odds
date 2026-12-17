class Game:
    """Orchestrates the entire simulation"""
    def __init__(self):
        # TODO: take care of dependencies
        self.running = False

    def start(self):
        """Start the simulation"""
        self.running = True
        self.run()

    def run(self):
        """Run the simulation by calling tick() repeatedly"""
        while self.running:
            if self.tick():
                self.running = False
                
        self.end()

    def tick(self):
        """Advance the simulation by a tick"""
        # TODO: implement
        return True

    def end(self):
        """Ends the simulation"""
        # TODO: implement
        return