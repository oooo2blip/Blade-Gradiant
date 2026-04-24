import pygame
from .state_manager import StateManager
from .states.play_state import PlayState
from config.settings import Settings

class Game:
    FIXED_DT = 1.0
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self.screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        pygame.display.set_caption(settings.TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.delta_time = 0
        self.accumulator = 0.0
        
        self.state_manager = StateManager()
        self._init_states()
        
    def _init_states(self):
        self.state_manager.register_state('play', PlayState(self))
        self.state_manager.change_state('play')
        
    def run(self):
        while self.running:
            raw_ms = self.clock.tick(self.settings.FPS)
            frame_ratio = raw_ms / 16.67  # 归一化到 60fps 基准帧
            self.accumulator += frame_ratio
            
            self._handle_events()
            
            # 固定时间步长：物理更新始终以 dt=1.0 执行
            while self.accumulator >= self.FIXED_DT:
                self.delta_time = self.FIXED_DT
                self._update()
                self.accumulator -= self.FIXED_DT
            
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
