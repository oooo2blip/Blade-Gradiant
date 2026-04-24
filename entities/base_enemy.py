import pygame
import math
import random
from physics.rigidbody import RigidBody
from animation.animator import Animator
from animation.animation_state import AnimationState
from animation.stick_renderer import StickFigureRenderer

class BaseEnemy(RigidBody):
    def __init__(self, x: float, y: float, settings, enemy_type: str, scale: float = 1.0):
        width = int(40 * scale)
        height = int(80 * scale)
        super().__init__(x, y, width, height, settings)
        
        self.settings = settings
        self.enemy_type = enemy_type
        self.scale = scale
        
        type_config = settings.ENEMY_TYPES.get(enemy_type, settings.ENEMY_TYPES['MELEE'])
        self.speed = type_config['speed']
        self.max_health = type_config['health']
        self.health = self.max_health
        self.damage = type_config['damage']
        self.patrol_range = type_config['patrol_range']
        self.vision_range = type_config['vision_range']
        self.attack_range = type_config['attack_range']
        self.attack_cooldown = type_config['attack_cooldown']
        self.hitstun_duration = type_config['hitstun_duration']
        
        self.is_dead = False
        self.facing_right = True
        self.patrol_start_x = x
        self.patrol_direction = 1
        
        self.is_chasing = False
        self.is_attacking = False
        self.is_winding_up = False
        self.attack_timer = 0
        self.attack_cooldown_timer = 0
        self.windup_timer = 0
        
        self.is_invincible = False
        self.invincible_timer = 0
        self.is_in_hitstun = False
        self.hitstun_timer = 0
        
        self.death_parts = []
        self.death_fade_timer = 0
        
        self.animator = Animator(enemy_type.lower())
        self.renderer = StickFigureRenderer(settings)
        
    def update(self, delta_time: float, platforms, player, projectiles):
        if self.is_dead:
            self._update_death(delta_time)
            return
            
        self._update_timers(delta_time)
        
        if self.is_in_hitstun:
            self.apply_gravity()
            self.update_position(delta_time)
            self.resolve_collisions(platforms)
            self.animator.update(delta_time)
            return
            
        self._update_ai(player, projectiles)
        
        if not self.is_attacking and not self.is_winding_up:
            self.apply_gravity()
            
        self.update_position(delta_time)
        self.resolve_collisions(platforms)
        
        if self.x < self.patrol_start_x - self.patrol_range:
            self.patrol_direction = 1
            self.facing_right = True
        elif self.x > self.patrol_start_x + self.patrol_range:
            self.patrol_direction = -1
            self.facing_right = False
            
        self._update_animation_state()
        self.animator.update(delta_time)
        
    def _update_ai(self, player, projectiles):
        distance_to_player = math.sqrt(
            (player.x - self.x) ** 2 + (player.y - self.y) ** 2
        )
        
        if player.is_dead:
            self.is_chasing = False
            self._patrol()
            return
            
        if distance_to_player < self.vision_range:
            self.is_chasing = True
            
            if player.x > self.x:
                self.facing_right = True
            else:
                self.facing_right = False
                
            if distance_to_player <= self.attack_range:
                if self.attack_cooldown_timer <= 0:
                    self._start_attack(player, projectiles)
                else:
                    self.vel_x = 0
            else:
                self._chase(player)
        else:
            self.is_chasing = False
            self._patrol()
            
    def _patrol(self):
        if self.is_attacking or self.is_winding_up:
            return
            
        self.vel_x = self.patrol_direction * self.speed * 0.5
        
    def _chase(self, player):
        if self.is_attacking or self.is_winding_up:
            return
            
        direction = 1 if player.x > self.x else -1
        self.vel_x = direction * self.speed
        
    def _start_attack(self, player, projectiles):
        pass
        
    def _execute_attack(self, player, projectiles):
        pass
        
    def _update_timers(self, delta_time: float):
        if self.attack_timer > 0:
            self.attack_timer -= delta_time
            if self.attack_timer <= 0:
                self.is_attacking = False
                
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= delta_time
            
        if self.windup_timer > 0:
            self.windup_timer -= delta_time
            if self.windup_timer <= 0:
                self.is_winding_up = False
                
        if self.invincible_timer > 0:
            self.invincible_timer -= delta_time
            if self.invincible_timer <= 0:
                self.is_invincible = False
                
        if self.hitstun_timer > 0:
            self.hitstun_timer -= delta_time
            if self.hitstun_timer <= 0:
                self.is_in_hitstun = False
                
    def _update_animation_state(self):
        if self.is_dead:
            return
            
        if self.is_in_hitstun:
            if self.animator.current_state != AnimationState.HIT:
                self.animator.change_state(AnimationState.HIT, force_reset=True)
            return
            
        if self.is_winding_up:
            if self.animator.current_state != AnimationState.WINDUP:
                self.animator.change_state(AnimationState.WINDUP, force_reset=True)
            return
            
        if self.is_attacking:
            if self.animator.current_state != AnimationState.ATTACK:
                self.animator.change_state(AnimationState.ATTACK, force_reset=True)
            return
            
        move_threshold = 0.5
        if abs(self.vel_x) > move_threshold:
            if self.animator.current_state != AnimationState.WALK:
                self.animator.change_state(AnimationState.WALK, force_reset=True)
        else:
            if self.animator.current_state != AnimationState.IDLE:
                self.animator.change_state(AnimationState.IDLE, force_reset=True)
                
    def take_damage(self, damage: float, knockback_dir: int = 1):
        if self.is_invincible or self.is_dead:
            return
            
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            self._init_death_animation()
            self.animator.change_state(AnimationState.DEAD, force_reset=True)
            return
            
        self.is_in_hitstun = True
        self.hitstun_timer = self.hitstun_duration
        self.is_invincible = True
        self.invincible_timer = self.hitstun_duration + 10
        
        self.vel_x = knockback_dir * self.settings.COMBAT['KNOCKBACK_BASE'] * 0.8
        self.vel_y = -4
        
        self.animator.change_state(AnimationState.HIT, force_reset=True)
        
    def get_attack_hitbox(self) -> pygame.Rect:
        if not self.is_attacking:
            return None
            
        attack_box = self.animator.get_attack_box()
        if not attack_box:
            return None
            
        offset_x = attack_box['offset_x']
        offset_y = attack_box['offset_y']
        width = attack_box['width']
        height = attack_box['height']
        
        if not self.facing_right:
            offset_x = -offset_x - width
            
        return pygame.Rect(
            int(self.x + offset_x * self.scale),
            int(self.y + offset_y * self.scale),
            int(width * self.scale),
            int(height * self.scale)
        )
        
    def _init_death_animation(self):
        self.death_parts = []
        pose = self.animator.get_current_pose()
        
        for _ in range(6):
            self.death_parts.append({
                'x': self.x + self.width // 2 + random.uniform(-10, 10),
                'y': self.y + self.height // 2 + random.uniform(-10, 10),
                'vel_x': random.uniform(-3, 3),
                'vel_y': random.uniform(-8, -3),
                'size': random.randint(3, 8),
                'rotation': random.uniform(0, math.pi * 2),
                'rot_speed': random.uniform(-0.2, 0.2)
            })
        self.death_fade_timer = 120
        
    def _update_death(self, delta_time: float):
        self.death_fade_timer -= delta_time
        
        for part in self.death_parts:
            part['vel_y'] += 0.3
            part['x'] += part['vel_x']
            part['y'] += part['vel_y']
            part['rotation'] += part['rot_speed']
            
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        if self.is_dead:
            alpha = max(0, int(self.death_fade_timer * 2.1))
            if alpha <= 0:
                return
                
            for part in self.death_parts:
                draw_x = int(part['x'] - offset_x)
                draw_y = int(part['y'] - offset_y)
                pygame.draw.circle(screen, (50, 50, 50), (draw_x, draw_y), part['size'])
            return
            
        if self.is_invincible:
            flash_interval = 4
            should_draw = int(self.invincible_timer / flash_interval) % 2 == 0
            if not should_draw:
                return
                
        current_pose = self.animator.get_current_pose()
        
        self.renderer.render(
            screen,
            self.x + self.width // 2,
            self.y + self.height,
            current_pose,
            self.facing_right,
            255,
            self.scale,
            offset_x,
            offset_y
        )
