import pygame
import random
from .particle import HitEffect

class CombatManager:
    def __init__(self, settings):
        self.settings = settings
        self.combo_count = 0
        self.combo_timer = 0
        self.last_hit_target = None
        
    def update(self, player, enemies, projectiles, particles):
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer <= 0:
                self.combo_count = 0
                
        self._check_player_attacks(player, enemies, particles)
        self._check_enemy_attacks(player, enemies, particles)
        self._check_projectiles(player, enemies, projectiles, particles)
        
    def _check_player_attacks(self, player, enemies, particles):
        if player.is_attacking:
            attack_hitbox = player.get_attack_hitbox()
            if attack_hitbox:
                for enemy in enemies:
                    if enemy.is_dead:
                        continue
                        
                    enemy_hitbox = enemy.get_hitbox()
                    if attack_hitbox.colliderect(enemy_hitbox):
                        if not enemy.is_invincible:
                            self._deal_damage_to_enemy(player, enemy, particles)
                            
    def _check_enemy_attacks(self, player, enemies, particles):
        for enemy in enemies:
            if enemy.is_dead:
                continue
                
            if enemy.is_attacking:
                attack_hitbox = enemy.get_attack_hitbox()
                if attack_hitbox:
                    player_hitbox = player.get_hitbox()
                    if attack_hitbox.colliderect(player_hitbox):
                        if not player.is_invincible:
                            self._deal_damage_to_player(enemy, player, particles)
                            
    def _check_projectiles(self, player, enemies, projectiles, particles):
        for projectile in projectiles[:]:
            proj_rect = projectile.get_rect()
            
            player_hitbox = player.get_hitbox()
            if proj_rect.colliderect(player_hitbox):
                if not player.is_invincible and not player.is_dead:
                    knockback_dir = 1 if projectile.vel_x > 0 else -1
                    player.take_damage(projectile.damage, knockback_dir)
                    hit_particles = HitEffect.create_hit_particles(
                        projectile.x, projectile.y, self.settings, 6
                    )
                    particles.extend(hit_particles)
                    projectiles.remove(projectile)
                    continue
                    
    def _deal_damage_to_enemy(self, player, enemy, particles):
        base_damage = 15
        
        combo_multiplier = self._get_combo_multiplier()
        random_multiplier = random.uniform(
            self.settings.COMBAT['HIT_RANDOM_MIN'],
            self.settings.COMBAT['HIT_RANDOM_MAX']
        )
        
        final_damage = base_damage * combo_multiplier * random_multiplier
        
        knockback_dir = 1 if player.facing_right else -1
        enemy.take_damage(final_damage, knockback_dir)
        
        self._increment_combo(enemy)
        
        hit_particles = HitEffect.create_hit_particles(
            enemy.x + enemy.width // 2,
            enemy.y + enemy.height // 2,
            self.settings,
            10
        )
        particles.extend(hit_particles)
        
    def _deal_damage_to_player(self, enemy, player, particles):
        base_damage = enemy.damage
        random_multiplier = random.uniform(
            self.settings.COMBAT['HIT_RANDOM_MIN'],
            self.settings.COMBAT['HIT_RANDOM_MAX']
        )
        
        final_damage = base_damage * random_multiplier
        
        knockback_dir = 1 if enemy.facing_right else -1
        player.take_damage(final_damage, knockback_dir)
        
        hit_particles = HitEffect.create_hit_particles(
            player.x + player.width // 2,
            player.y + player.height // 2,
            self.settings,
            8
        )
        particles.extend(hit_particles)
        
        self._reset_combo()
        
    def _increment_combo(self, target):
        if self.last_hit_target == target:
            self.combo_count += 1
        else:
            self.combo_count = 1
            self.last_hit_target = target
            
        self.combo_timer = self.settings.COMBAT['COMBO_TIMEOUT']
        
    def _reset_combo(self):
        self.combo_count = 0
        self.combo_timer = 0
        self.last_hit_target = None
        
    def _get_combo_multiplier(self) -> float:
        if self.combo_count <= 1:
            return self.settings.COMBAT['COMBO_DAMAGE_MULTIPLIER_BASE']
            
        multiplier = (
            self.settings.COMBAT['COMBO_DAMAGE_MULTIPLIER_BASE'] +
            (self.combo_count - 1) * self.settings.COMBAT['COMBO_DAMAGE_MULTIPLIER_PER_HIT']
        )
        
        return min(multiplier, self.settings.COMBAT['MAX_COMBO_MULTIPLIER'])
