class Settings:
    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720
    FPS = 60
    TITLE = "火柴人横版动作游戏"
    
    GRAVITY = 0.8
    MAX_FALL_SPEED = 15
    
    PLAYER_SPEED = 5
    PLAYER_JUMP_FORCE = -14
    PLAYER_SHORT_JUMP_FORCE = -10
    PLAYER_DASH_SPEED = 15
    PLAYER_DASH_DURATION = 10
    PLAYER_DASH_COOLDOWN = 60
    PLAYER_DODGE_DURATION = 20
    PLAYER_DODGE_COOLDOWN = 90
    PLAYER_MAX_HEALTH = 100
    PLAYER_INVINCIBLE_DURATION = 60
    PLAYER_HITSTUN_DURATION = 20
    
    COLORS = {
        'BLACK': (0, 0, 0),
        'WHITE': (255, 255, 255),
        'RED': (255, 50, 50),
        'BLUE': (50, 150, 255),
        'GRAY': (100, 100, 100),
        'DARK_GRAY': (50, 50, 50),
        'LIGHT_GRAY': (200, 200, 200),
        'YELLOW': (255, 200, 0),
        'ORANGE': (255, 150, 50),
        'PURPLE': (180, 50, 255),
        'GREEN': (50, 200, 100)
    }
    
    ENEMY_TYPES = {
        'MELEE': {
            'speed': 2,
            'health': 50,
            'damage': 10,
            'patrol_range': 150,
            'vision_range': 300,
            'attack_range': 60,
            'attack_cooldown': 60,
            'hitstun_duration': 15,
            'description': '近战小兵'
        },
        'RANGED': {
            'speed': 1.5,
            'health': 40,
            'damage': 15,
            'patrol_range': 100,
            'vision_range': 400,
            'attack_range': 350,
            'attack_cooldown': 90,
            'hitstun_duration': 12,
            'description': '远程弓箭手'
        },
        'HEAVY': {
            'speed': 1,
            'health': 120,
            'damage': 25,
            'patrol_range': 80,
            'vision_range': 250,
            'attack_range': 80,
            'attack_cooldown': 120,
            'hitstun_duration': 25,
            'description': '重装兵'
        },
        'HYBRID': {
            'speed': 2.5,
            'health': 80,
            'damage': 18,
            'patrol_range': 120,
            'vision_range': 350,
            'attack_range': 100,
            'attack_cooldown': 80,
            'hitstun_duration': 18,
            'description': '混合型'
        }
    }
    
    COMBAT = {
        'COMBO_TIMEOUT': 90,
        'COMBO_DAMAGE_MULTIPLIER_BASE': 1.0,
        'COMBO_DAMAGE_MULTIPLIER_PER_HIT': 0.1,
        'MAX_COMBO_MULTIPLIER': 3.0,
        'KNOCKBACK_BASE': 8,
        'HIT_RANDOM_MIN': 0.8,
        'HIT_RANDOM_MAX': 1.2
    }
