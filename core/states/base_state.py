class BaseState:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        
    def enter(self):
        pass
        
    def exit(self):
        pass
        
    def handle_event(self, event):
        pass
        
    def update(self, delta_time: float):
        pass
        
    def render(self, screen):
        pass
