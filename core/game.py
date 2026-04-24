import pygame
from .state_manager import StateManager
from .states.play_state import PlayState
from config.settings import Settings

class Game:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.delta_time = 0
        
        self.state_manager = StateManager()
        self._init_states()
        
    def _init_states(self):
        self.state_manager.register_state('play', PlayState(self))
        self.state_manager.change_state('play')
        
    def run(self):
        while self.running:
            self.clock.tick(self.settings.FPS)
            self.delta_time = 1.0
            
            self._handle_events()
            self._update()
            self._render()
            
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
            self.state_manager.handle_event(event)
            
    def _update(self):
        self.state_manager.update(self.delta_time)
        
    def _render(self):
        self.screen.fill(self.settings.COLORS['DARK_GRAY'])
        self.state_manager.render(self.screen)
        pygame.display.flip()
