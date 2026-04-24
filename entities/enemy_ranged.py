import pygame
import math
from .base_enemy import BaseEnemy
from animation.animation_state import AnimationState
from combat.projectile import Projectile

class RangedEnemy(BaseEnemy):
    def __init__(self, x: float, y: float, settings):
        super().__init__(x, y, settings, 'RANGED', scale=0.95)
        self.windup_duration = 30
        self.preferred_distance = 200
        
    def _update_ai(self, player, projectiles):
        if self.is_winding_up and self.windup_timer <= 0:
            self.is_winding_up = False
            self._execute_attack(player, projectiles)
            
        if self.is_chasing and not self.is_attacking and not self.is_winding_up:
            distance_to_player = math.sqrt(
                (player.x - self.x) ** 2 + (player.y - self.y) ** 2
            )
            
            if distance_to_player < self.preferred_distance:
                direction = -1 if player.x > self.x else 1
                self.vel_x = direction * self.speed
            elif distance_to_player > self.preferred_distance + 50:
                direction = 1 if player.x > self.x else -1
                self.vel_x = direction * self.speed
            else:
                self.vel_x = 0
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
        self.attack_timer = 20
        self.attack_cooldown_timer = self.attack_cooldown
        self.animator.change_state(AnimationState.ATTACK, force_reset=True)
        
        direction = 1 if self.facing_right else -1
        arrow = Projectile(
            x=self.x + self.width // 2,
            y=self.y + self.height // 2,
            vel_x=direction * 8,
            vel_y=0,
            damage=self.damage,
            settings=self.settings,
            color=self.settings.COLORS['RED'],
            width=20,
            height=4,
            lifetime=90
        )
        projectiles.append(arrow)
