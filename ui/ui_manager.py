import pygame

class UIManager:
    def __init__(self, settings, player):
        self.settings = settings
        self.player = player
        
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        
        self.combo_count = 0
        self.combo_timer = 0
        self.combo_display_timer = 0
        
    def _init_fonts(self):
        if self.font_large is None:
            try:
                self.font_large = pygame.font.Font(None, 64)
                self.font_medium = pygame.font.Font(None, 48)
                self.font_small = pygame.font.Font(None, 32)
            except:
                self.font_large = pygame.font.SysFont('arial', 64)
                self.font_medium = pygame.font.SysFont('arial', 48)
                self.font_small = pygame.font.SysFont('arial', 32)
                
    def update(self, combo_count: int, combo_timer: int):
        self._init_fonts()
        
        if combo_count != self.combo_count:
            self.combo_count = combo_count
            self.combo_display_timer = 60
            
        self.combo_timer = combo_timer
        
        if self.combo_display_timer > 0:
            self.combo_display_timer -= 1
            
    def render(self, screen):
        self._init_fonts()
        self._render_health_bar(screen)
        self._render_combo_counter(screen)
        self._render_enemy_health(screen)
        
    def _render_health_bar(self, screen):
        bar_width = 300
        bar_height = 25
        x = 20
        y = 20
        
        border_rect = pygame.Rect(x - 2, y - 2, bar_width + 4, bar_height + 4)
        pygame.draw.rect(screen, self.settings.COLORS['BLACK'], border_rect)
        
        bg_rect = pygame.Rect(x, y, bar_width, bar_height)
        pygame.draw.rect(screen, self.settings.COLORS['DARK_GRAY'], bg_rect)
        
        health_ratio = self.player.health / self.player.max_health
        fill_width = int(bar_width * health_ratio)
        
        if fill_width > 0:
            fill_rect = pygame.Rect(x, y, fill_width, bar_height)
            
            if health_ratio > 0.5:
                color = self.settings.COLORS['GREEN']
            elif health_ratio > 0.25:
                color = self.settings.COLORS['YELLOW']
            else:
                color = self.settings.COLORS['RED']
                
            pygame.draw.rect(screen, color, fill_rect)
            
        text = self.font_small.render(f"HP: {int(self.player.health)}/{self.player.max_health}", True, self.settings.COLORS['WHITE'])
        screen.blit(text, (x + 5, y + bar_height + 5))
        
    def _render_combo_counter(self, screen):
        if self.combo_count <= 1 or self.combo_display_timer <= 0:
            return
            
        screen_width = self.settings.SCREEN_WIDTH
        
        combo_text = f"{self.combo_count} COMBO"
        if self.combo_count >= 10:
            combo_text += "!"
        elif self.combo_count >= 5:
            combo_text += "!!"
            
        text_surface = self.font_large.render(combo_text, True, self.settings.COLORS['ORANGE'])
        text_rect = text_surface.get_rect()
        text_rect.centerx = screen_width - 100
        text_rect.centery = 80
        
        shadow_surface = self.font_large.render(combo_text, True, self.settings.COLORS['BLACK'])
        screen.blit(shadow_surface, (text_rect.x + 3, text_rect.y + 3))
        screen.blit(text_surface, text_rect)
        
        if self.combo_count >= 3:
            multiplier = min(
                self.settings.COMBAT['COMBO_DAMAGE_MULTIPLIER_BASE'] +
                (self.combo_count - 1) * self.settings.COMBAT['COMBO_DAMAGE_MULTIPLIER_PER_HIT'],
                self.settings.COMBAT['MAX_COMBO_MULTIPLIER']
            )
            multiplier_text = f"x{multiplier:.1f} DAMAGE"
            multiplier_surface = self.font_small.render(multiplier_text, True, self.settings.COLORS['YELLOW'])
            multiplier_rect = multiplier_surface.get_rect()
            multiplier_rect.centerx = screen_width - 100
            multiplier_rect.y = text_rect.bottom + 5
            screen.blit(multiplier_surface, multiplier_rect)
            
    def _render_enemy_health(self, screen):
        pass
