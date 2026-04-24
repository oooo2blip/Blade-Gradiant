import pygame
from .base_enemy import BaseEnemy
from animation.animation_state import AnimationState

class MeleeEnemy(BaseEnemy):
    def __init__(self, x: float, y: float, settings):
        super().__init__(x, y, settings, 'MELEE', scale=1.0)
        self.windup_duration = 20
        
    def _start_attack(self, player, projectiles):
        if self.attack_cooldown_timer <= 0:
            self.is_winding_up = True
            self.windup_timer = self.windup_duration
            self.vel_x = 0
            self.animator.change_state(AnimationState.WINDUP, force_reset=True)
            
    def _update_ai(self, player, projectiles):
        if self.is_winding_up and self.windup_timer <= 0:
            self.is_winding_up = False
            self._execute_attack(player, projectiles)
            
        super()._update_ai(player, projectiles)
        
    def _execute_attack(self, player, projectiles):
        self.is_attacking = True
        self.attack_timer = 25
        self.attack_cooldown_timer = self.attack_cooldown
        self.animator.change_state(AnimationState.ATTACK, force_reset=True)
