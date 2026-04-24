class Camera:
    def __init__(self, screen_width: int, screen_height: int, world_width: int, world_height: int):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.world_width = world_width
        self.world_height = world_height
        self.x = 0
        self.y = 0
        self.smoothing = 0.08
        
    def follow(self, target):
        target_x = target.x - self.screen_width // 2 + target.width // 2
        target_y = target.y - self.screen_height // 2 + target.height // 2
        
        self.x += (target_x - self.x) * self.smoothing
        self.y += (target_y - self.y) * self.smoothing
        
        self.x = max(0, min(self.x, self.world_width - self.screen_width))
        self.y = max(0, min(self.y, self.world_height - self.screen_height))
        
    def get_offset(self):
        return int(self.x), int(self.y)
