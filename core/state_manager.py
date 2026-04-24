class StateManager:
    def __init__(self):
        self.states = {}
        self.current_state = None
        
    def register_state(self, name: str, state):
        self.states[name] = state
        
    def change_state(self, name: str):
        if self.current_state:
            self.current_state.exit()
        self.current_state = self.states.get(name)
        if self.current_state:
            self.current_state.enter()
            
    def handle_event(self, event):
        if self.current_state:
            self.current_state.handle_event(event)
            
    def update(self, delta_time: float):
        if self.current_state:
            self.current_state.update(delta_time)
            
    def render(self, screen):
        if self.current_state:
            self.current_state.render(screen)
