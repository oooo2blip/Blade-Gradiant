import pygame
import math
import random

class Particle:
    def __init__(self, x: float, y: float, vel_x: float, vel_y: float,
                 settings, color: tuple = None, size: int = 4, 
                 lifetime: int = 30, gravity: float = 0.2):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.settings = settings
        
        if color is None:
            color = random.choice([
                settings.COLORS['RED'],
                settings.COLORS['ORANGE'],
                settings.COLORS['YELLOW']
            ])
        self.color = color
        self.size = size
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.gravity = gravity
        
    def update(self, delta_time: float):
        self.vel_y += self.gravity
        self.x += self.vel_x * delta_time
        self.y += self.vel_y * delta_time
        self.lifetime -= delta_time
        
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        alpha = max(0, int(255 * (self.lifetime / self.max_lifetime)))
        draw_x = int(self.x - offset_x)
        draw_y = int(self.y - offset_y)
        
        surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(surface, (*self.color, alpha), (self.size, self.size), self.size)
        screen.blit(surface, (draw_x - self.size, draw_y - self.size))


class HitEffect:
    @staticmethod
    def create_hit_particles(x: float, y: float, settings, count: int = 8):
        particles = []
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 6)
            particles.append(Particle(
                x=x,
                y=y,
                vel_x=math.cos(angle) * speed,
                vel_y=math.sin(angle) * speed,
                settings=settings,
                color=settings.COLORS['RED'],
                size=random.randint(3, 6),
                lifetime=random.randint(20, 40),
                gravity=0.15
            ))
        return particles
