import pygame

class Platform:
    def __init__(self, x: int, y: int, width: int, height: int, color: tuple):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.is_one_way = False
        
    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        rect = pygame.Rect(
            self.x - offset_x,
            self.y - offset_y,
            self.width,
            self.height
        )
        pygame.draw.rect(screen, self.color, rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 1)


class OneWayPlatform(Platform):
    def __init__(self, x: int, y: int, width: int, height: int, color: tuple):
        super().__init__(x, y, width, height, color)
        self.is_one_way = True
        
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        rect = pygame.Rect(
            self.x - offset_x,
            self.y - offset_y,
            self.width,
            self.height
        )
        pygame.draw.rect(screen, self.color, rect)
        pygame.draw.line(
            screen,
            (255, 255, 255),
            (rect.left, rect.top),
            (rect.right, rect.top),
            2
        )
