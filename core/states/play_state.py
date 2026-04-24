import pygame
import random
from .base_state import BaseState
from entities.player import Player
from entities.enemy_melee import MeleeEnemy
from entities.enemy_ranged import RangedEnemy
from entities.enemy_heavy import HeavyEnemy
from entities.enemy_hybrid import HybridEnemy
from physics.platform import Platform, OneWayPlatform
from combat.combat_manager import CombatManager
from ui.ui_manager import UIManager
from camera import Camera

class PlayState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        self.player = None
        self.enemies = []
        self.platforms = []
        self.projectiles = []
        self.particles = []
        self.combat_manager = None
        self.ui_manager = None
        self.camera = None
        
    def enter(self):
        self._init_world()
        self._init_player()
        self._init_enemies()
        self.combat_manager = CombatManager(self.settings)
        self.ui_manager = UIManager(self.settings, self.player)
        self.camera = Camera(self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT, 2000, 1000)
        
    def _init_world(self):
        self.platforms = [
            Platform(0, 650, 2000, 70, self.settings.COLORS['GRAY']),
            Platform(200, 500, 300, 30, self.settings.COLORS['GRAY']),
            OneWayPlatform(600, 400, 250, 20, self.settings.COLORS['LIGHT_GRAY']),
            Platform(900, 300, 200, 30, self.settings.COLORS['GRAY']),
            OneWayPlatform(1200, 450, 300, 20, self.settings.COLORS['LIGHT_GRAY']),
            Platform(1600, 350, 250, 30, self.settings.COLORS['GRAY']),
            OneWayPlatform(300, 300, 200, 20, self.settings.COLORS['LIGHT_GRAY']),
            Platform(700, 200, 180, 30, self.settings.COLORS['GRAY']),
        ]
        
    def _init_player(self):
        self.player = Player(100, 500, self.settings)
        
    def _init_enemies(self):
        self.enemies = [
            MeleeEnemy(400, 450, self.settings),
            RangedEnemy(800, 250, self.settings),
            HeavyEnemy(1000, 250, self.settings),
            MeleeEnemy(1400, 400, self.settings),
            HybridEnemy(1700, 300, self.settings),
            RangedEnemy(500, 600, self.settings),
        ]
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP or event.key == pygame.K_w or event.key == pygame.K_SPACE:
                self.player.jump()
            elif event.key == pygame.K_j or event.key == pygame.K_z:
                self.player.attack()
            elif event.key == pygame.K_k or event.key == pygame.K_x:
                self.player.dash()
            elif event.key == pygame.K_l or event.key == pygame.K_c:
                self.player.dodge()
        elif event.type == pygame.KEYUP:
            if event.key in [pygame.K_UP, pygame.K_w, pygame.K_SPACE]:
                self.player.cancel_jump()
                
    def _update_input(self):
        keys = pygame.key.get_pressed()
        
        move_left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        move_right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
        
        if move_left and not move_right:
            self.player.move_left()
        elif move_right and not move_left:
            self.player.move_right()
        else:
            self.player.stop_move()
                
    def update(self, delta_time: float):
        self._update_input()
        self.player.update(delta_time, self.platforms)
        self.camera.follow(self.player)
        
        for enemy in self.enemies:
            enemy.update(delta_time, self.platforms, self.player, self.projectiles)
            
        self._update_projectiles(delta_time)
        self._update_particles(delta_time)
        self.combat_manager.update(self.player, self.enemies, self.projectiles, self.particles)
        self.ui_manager.update(self.combat_manager.combo_count, self.combat_manager.combo_timer)
        
        self._cleanup_dead()
        
    def _update_projectiles(self, delta_time: float):
        for projectile in self.projectiles[:]:
            projectile.update(delta_time)
            if projectile.lifetime <= 0:
                self.projectiles.remove(projectile)
                
    def _update_particles(self, delta_time: float):
        for particle in self.particles[:]:
            particle.update(delta_time)
            if particle.lifetime <= 0:
                self.particles.remove(particle)
                
    def _cleanup_dead(self):
        self.enemies = [e for e in self.enemies if not e.is_dead]
        
    def render(self, screen):
        screen.fill(self.settings.COLORS['DARK_GRAY'])
        
        offset_x, offset_y = self.camera.get_offset()
        
        for platform in self.platforms:
            platform.render(screen, offset_x, offset_y)
            
        for particle in self.particles:
            particle.render(screen, offset_x, offset_y)
            
        for projectile in self.projectiles:
            projectile.render(screen, offset_x, offset_y)
            
        for enemy in self.enemies:
            enemy.render(screen, offset_x, offset_y)
            
        self.player.render(screen, offset_x, offset_y)
        
        self.ui_manager.render(screen)
