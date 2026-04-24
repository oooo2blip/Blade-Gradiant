import pygame
import math
import random
from .base_enemy import BaseEnemy
from animation.animation_state import AnimationState
from combat.projectile import Projectile

class HybridEnemy(BaseEnemy):
    def __init__(self, x: float, y: float, settings):
        super().__init__(x, y, settings, 'HYBRID', scale=1.1)
        self.windup_duration = 25
        self.attack_mode = 'melee'
        self.mode_switch_timer = 0
        
    def _update_ai(self, player, projectiles):
        if self.mode_switch_timer > 0:
            self.mode_switch_timer -= 1
            
        if self.is_winding_up and self.windup_timer <= 0:
            self.is_winding_up = False
            self._execute_attack(player, projectiles)
            
        if self.is_chasing and not self.is_attacking and not self.is_winding_up:
            distance_to_player = math.sqrt(
                (player.x - self.x) ** 2 + (player.y - self.y) ** 2
            )
            
            if self.mode_switch_timer <= 0 and random.random() < 0.02:
                self.attack_mode = 'ranged' if self.attack_mode == 'melee' else 'melee'
                self.mode_switch_timer = 120
                
            if self.attack_mode == 'ranged':
                if distance_to_player < 150:
                    direction = -1 if player.x > self.x else 1
                    self.vel_x = direction * self.speed * 1.5
                elif distance_to_player > 300:
                    direction = 1 if player.x > self.x else -1
                    self.vel_x = direction * self.speed
                else:
                    self.vel_x = 0
            else:
                direction = 1 if player.x > self.x else -1
                self.vel_x = direction * self.speed * 1.3
        else:
            super()._update_ai(player, projectiles)
            
    def _start_attack(self, player, projectiles):
        if self.attack_cooldown_timer <= 0:
            self.is_winding_up = True
            self.windup_timer = self.windup_duration
            self.vel_x = 0
            self.animator.change_state(AnimationState.WINDUP, force_reset=True)
            
    def _execute_attack(self, player, projectiles):
        self.is_attacking = True
        self.attack_timer = 25
        self.attack_cooldown_timer = self.attack_cooldown
        self.animator.change_state(AnimationState.ATTACK, force_reset=True)
        
        if self.attack_mode == 'ranged':
            direction = 1 if self.facing_right else -1
            
            angles = [-0.2, 0, 0.2]
            for angle in angles:
                speed = 7
                vel_x = direction * speed * math.cos(angle)
                vel_y = speed * math.sin(angle)
                
                projectile = Projectile(
                    x=self.x + self.width // 2,
                    y=self.y + self.height // 2,
                    vel_x=vel_x,
                    vel_y=vel_y,
                    damage=self.damage * 0.7,
                    settings=self.settings,
                    color=self.settings.COLORS['PURPLE'],
                    width=12,
                    height=12,
                    lifetime=80,
                    is_circular=True
                )
                projectiles.append(projectile)
