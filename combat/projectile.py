import pygame
import math

class Projectile:
    def __init__(self, x: float, y: float, vel_x: float, vel_y: float, 
                 damage: float, settings, color: tuple, 
                 width: int = 10, height: int = 10, 
                 lifetime: int = 120, is_circular: bool = False):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.damage = damage
        self.settings = settings
        self.color = color
        self.width = width
        self.height = height
        self.lifetime = lifetime
        self.is_circular = is_circular
        self.rotation = math.atan2(vel_y, vel_x)
        
    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(
            int(self.x - self.width // 2),
            int(self.y - self.height // 2),
            self.width,
            self.height
        )
        
    def update(self, delta_time: float):
        self.x += self.vel_x * delta_time
        self.y += self.vel_y * delta_time
        self.lifetime -= delta_time
        
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        draw_x = int(self.x - offset_x)
        draw_y = int(self.y - offset_y)
        
        if self.is_circular:
            radius = self.width // 2
            pygame.draw.circle(screen, self.color, (draw_x, draw_y), radius)
        else:
            surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            pygame.draw.rect(surface, self.color, (0, 0, self.width, self.height))
            
            rotated = pygame.transform.rotate(surface, -math.degrees(self.rotation))
            rect = rotated.get_rect(center=(draw_x, draw_y))
            screen.blit(rotated, rect)
