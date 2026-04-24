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
        
        self.TARGET_FPS = settings.FPS
        self.FIXED_TIMESTEP = 1.0
        self.MAX_ACCUMULATED = 5.0
        self.accumulator = 0.0
        
        self.state_manager = StateManager()
        self._init_states()
        
    def _init_states(self):
        self.state_manager.register_state('play', PlayState(self))
        self.state_manager.change_state('play')
        
    def run(self):
        while self.running:
            raw_dt = self.clock.tick(self.TARGET_FPS)
            
            self._handle_events()
            
            scaling_factor = raw_dt / 16.67
            
            self.accumulator += scaling_factor
            
            if self.accumulator > self.MAX_ACCUMULATED:
                self.accumulator = self.MAX_ACCUMULATED
            
            while self.accumulator >= self.FIXED_TIMESTEP:
                self._update(self.FIXED_TIMESTEP)
                self.accumulator -= self.FIXED_TIMESTEP
            
            self._render()
            
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
            self.state_manager.handle_event(event)
            
    def _update(self, delta_time: float):
        self.state_manager.update(delta_time)
        
    def _render(self):
        self.screen.fill(self.settings.COLORS['DARK_GRAY'])
        self.state_manager.render(self.screen)
        pygame.display.flip()
