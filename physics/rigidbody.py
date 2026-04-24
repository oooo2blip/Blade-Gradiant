import pygame

class RigidBody:
    def __init__(self, x: float, y: float, width: int, height: int, settings):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.settings = settings
        
        self.vel_x = 0.0
        self.vel_y = 0.0
        
        self.is_grounded = False
        self.is_on_platform = False
        self.gravity_scale = 1.0
        
    def apply_gravity(self):
        if not self.is_grounded:
            self.vel_y += self.settings.GRAVITY * self.gravity_scale
            if self.vel_y > self.settings.MAX_FALL_SPEED:
                self.vel_y = self.settings.MAX_FALL_SPEED
                
    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
    
    def get_hitbox(self) -> pygame.Rect:
        return pygame.Rect(int(self.x + 5), int(self.y + 5), self.width - 10, self.height - 10)
    
    def check_collision(self, other_rect: pygame.Rect) -> bool:
        return self.get_rect().colliderect(other_rect)
    
    def update_position(self, delta_time: float):
        self.x += self.vel_x * delta_time
        self.y += self.vel_y * delta_time
        
    def resolve_collisions(self, platforms):
        self.is_grounded = False
        self.is_on_platform = False
        
        rect = self.get_rect()
        
        for platform in platforms:
            if platform.is_one_way:
                if self.vel_y >= 0:
                    platform_rect = platform.get_rect()
                    if rect.colliderect(platform_rect):
                        prev_bottom = rect.bottom - (self.vel_y * 1.0)
                        if prev_bottom <= platform_rect.top + 5:
                            self.y = platform_rect.top - self.height
                            self.vel_y = 0
                            self.is_grounded = True
                            self.is_on_platform = True
            else:
                platform_rect = platform.get_rect()
                
                if rect.colliderect(platform_rect):
                    overlap_left = (rect.right - platform_rect.left)
                    overlap_right = (platform_rect.right - rect.left)
                    overlap_top = (rect.bottom - platform_rect.top)
                    overlap_bottom = (platform_rect.bottom - rect.top)
                    
                    min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)
                    
                    if min_overlap == overlap_top and self.vel_y >= 0:
                        self.y = platform_rect.top - self.height
                        self.vel_y = 0
                        self.is_grounded = True
                    elif min_overlap == overlap_bottom and self.vel_y < 0:
                        self.y = platform_rect.bottom
                        self.vel_y = 0
                    elif min_overlap == overlap_left:
                        self.x = platform_rect.left - self.width
                        self.vel_x = 0
                    elif min_overlap == overlap_right:
                        self.x = platform_rect.right
                        self.vel_x = 0
