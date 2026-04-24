import pygame
from physics.rigidbody import RigidBody
from animation.animator import Animator
from animation.animation_state import AnimationState
from animation.stick_renderer import StickFigureRenderer

class Player(RigidBody):
    def __init__(self, x: float, y: float, settings):
        super().__init__(x, y, 40, 80, settings)
        self.settings = settings
        
        self.max_health = settings.PLAYER_MAX_HEALTH
        self.health = self.max_health
        self.is_dead = False
        
        self.facing_right = True
        self.move_direction = 0
        
        self.can_jump = True
        self.can_double_jump = True
        self.is_jumping = False
        self.jump_held = False
        
        self.is_dashing = False
        self.dash_timer = 0
        self.dash_cooldown_timer = 0
        
        self.is_dodging = False
        self.dodge_timer = 0
        self.dodge_cooldown_timer = 0
        
        self.is_attacking = False
        self.attack_timer = 0
        self.attack_cooldown_timer = 0
        
        self.is_invincible = False
        self.invincible_timer = 0
        
        self.is_in_hitstun = False
        self.hitstun_timer = 0
        
        self.afterimages = []
        
        self.animator = Animator('player')
        self.renderer = StickFigureRenderer(settings)
        
    def move_left(self):
        if self.is_in_hitstun or self.is_dead:
            return
        self.move_direction = -1
        self.facing_right = False
        
    def move_right(self):
        if self.is_in_hitstun or self.is_dead:
            return
        self.move_direction = 1
        self.facing_right = True
        
    def stop_move(self):
        self.move_direction = 0
        
    def jump(self):
        if self.is_in_hitstun or self.is_dead or self.is_dashing or self.is_dodging:
            return
            
        if self.is_grounded and self.can_jump:
            self.vel_y = self.settings.PLAYER_SHORT_JUMP_FORCE
            self.is_grounded = False
            self.is_jumping = True
            self.jump_held = True
            self.can_double_jump = True
            self.animator.change_state(AnimationState.JUMP, force_reset=True)
        elif not self.is_grounded and self.can_double_jump:
            self.vel_y = self.settings.PLAYER_JUMP_FORCE * 0.85
            self.can_double_jump = False
            self.is_jumping = True
            self.animator.change_state(AnimationState.JUMP, force_reset=True)
            self._add_afterimage()
            
    def cancel_jump(self):
        if self.jump_held and self.vel_y < 0:
            self.vel_y *= 0.5
        self.jump_held = False
        
    def dash(self):
        if self.is_in_hitstun or self.is_dead or self.is_dodging:
            return
            
        if self.dash_cooldown_timer <= 0:
            self.is_dashing = True
            self.dash_timer = self.settings.PLAYER_DASH_DURATION
            self.dash_cooldown_timer = self.settings.PLAYER_DASH_COOLDOWN
            self.gravity_scale = 0
            self.is_invincible = True
            
            dash_dir = 1 if self.facing_right else -1
            self.vel_x = dash_dir * self.settings.PLAYER_DASH_SPEED
            self.vel_y = 0
            
            self.animator.change_state(AnimationState.DASH, force_reset=True)
            self._add_afterimage()
            
    def dodge(self):
        if self.is_in_hitstun or self.is_dead or self.is_dashing:
            return
            
        if self.dodge_cooldown_timer <= 0:
            self.is_dodging = True
            self.dodge_timer = self.settings.PLAYER_DODGE_DURATION
            self.dodge_cooldown_timer = self.settings.PLAYER_DODGE_COOLDOWN
            self.gravity_scale = 0.3
            self.is_invincible = True
            
            dodge_dir = 1 if self.facing_right else -1
            if self.move_direction != 0:
                dodge_dir = self.move_direction
            self.vel_x = dodge_dir * self.settings.PLAYER_SPEED * 2.5
            self.vel_y = -2
            
            self.animator.change_state(AnimationState.DODGE, force_reset=True)
            self._add_afterimage()
            
    def attack(self):
        if self.is_in_hitstun or self.is_dead or self.is_dashing or self.is_dodging:
            return
            
        if self.attack_cooldown_timer <= 0 and not self.is_attacking:
            self.is_attacking = True
            self.attack_timer = 25
            self.attack_cooldown_timer = 30
            
            self.animator.change_state(AnimationState.ATTACK, force_reset=True)
            
    def take_damage(self, damage: float, knockback_dir: int = 1):
        if self.is_invincible or self.is_dead:
            return
            
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            self.animator.change_state(AnimationState.DEAD, force_reset=True)
            return
            
        self.is_in_hitstun = True
        self.hitstun_timer = self.settings.PLAYER_HITSTUN_DURATION
        self.is_invincible = True
        self.invincible_timer = self.settings.PLAYER_INVINCIBLE_DURATION
        
        self.vel_x = knockback_dir * self.settings.COMBAT['KNOCKBACK_BASE']
        self.vel_y = -5
        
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
            int(self.x + offset_x),
            int(self.y + offset_y),
            width,
            height
        )
        
    def _add_afterimage(self):
        pose = self.animator.get_current_pose().copy()
        self.afterimages.append({
            'x': self.x + self.width // 2,
            'y': self.y + self.height,
            'pose': pose,
            'facing_right': self.facing_right,
            'alpha': 200,
            'timer': 15
        })
        
    def update(self, delta_time: float, platforms):
        if self.is_dead:
            self.animator.update(delta_time)
            self._update_afterimages(delta_time)
            return
            
        self._update_timers(delta_time)
        
        if not self.is_dashing and not self.is_dodging and not self.is_in_hitstun:
            target_vel_x = self.move_direction * self.settings.PLAYER_SPEED
            if self.vel_x < target_vel_x:
                self.vel_x = min(self.vel_x + 0.8, target_vel_x)
            elif self.vel_x > target_vel_x:
                self.vel_x = max(self.vel_x - 0.8, target_vel_x)
            else:
                self.vel_x *= 0.8
                
        if not self.is_dashing:
            self.apply_gravity()
            
        self.update_position(delta_time)
        self.resolve_collisions(platforms)
        
        if self.is_grounded:
            self.can_jump = True
            self.can_double_jump = True
            self.is_jumping = False
            
        self._update_animation_state()
        self.animator.update(delta_time)
        
        if self.is_dashing and self.dash_timer < self.settings.PLAYER_DASH_DURATION - 2:
            if len(self.afterimages) < 5:
                self._add_afterimage()
                
        self._update_afterimages(delta_time)
        
    def _update_timers(self, delta_time: float):
        if self.dash_timer > 0:
            self.dash_timer -= delta_time
            if self.dash_timer <= 0:
                self.is_dashing = False
                self.gravity_scale = 1.0
                self.is_invincible = False
                self.vel_x *= 0.3
                
        if self.dash_cooldown_timer > 0:
            self.dash_cooldown_timer -= delta_time
            
        if self.dodge_timer > 0:
            self.dodge_timer -= delta_time
            if self.dodge_timer <= 0:
                self.is_dodging = False
                self.gravity_scale = 1.0
                self.is_invincible = False
                
        if self.dodge_cooldown_timer > 0:
            self.dodge_cooldown_timer -= delta_time
            
        if self.attack_timer > 0:
            self.attack_timer -= delta_time
            if self.attack_timer <= 0:
                self.is_attacking = False
                
        if self.attack_cooldown_timer > 0:
            self.attack_cooldown_timer -= delta_time
            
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
            
        if self.is_dashing:
            if self.animator.current_state != AnimationState.DASH:
                self.animator.change_state(AnimationState.DASH, force_reset=True)
            return
            
        if self.is_dodging:
            if self.animator.current_state != AnimationState.DODGE:
                self.animator.change_state(AnimationState.DODGE, force_reset=True)
            return
            
        if self.is_attacking:
            if self.animator.current_state != AnimationState.ATTACK:
                self.animator.change_state(AnimationState.ATTACK, force_reset=True)
            return
            
        if not self.is_grounded:
            if self.vel_y < 0:
                if self.animator.current_state != AnimationState.JUMP:
                    self.animator.change_state(AnimationState.JUMP, force_reset=True)
            else:
                if self.animator.current_state != AnimationState.FALL:
                    self.animator.change_state(AnimationState.FALL, force_reset=True)
            return
            
        move_threshold = 0.5
        if abs(self.vel_x) > move_threshold:
            if self.animator.current_state != AnimationState.WALK:
                self.animator.change_state(AnimationState.WALK, force_reset=True)
        else:
            if self.animator.current_state != AnimationState.IDLE:
                self.animator.change_state(AnimationState.IDLE, force_reset=True)
                
    def _update_afterimages(self, delta_time: float):
        for afterimage in self.afterimages[:]:
            afterimage['timer'] -= delta_time
            afterimage['alpha'] -= 15
            if afterimage['timer'] <= 0 or afterimage['alpha'] <= 0:
                self.afterimages.remove(afterimage)
                
    def render(self, screen, offset_x: int = 0, offset_y: int = 0):
        for afterimage in self.afterimages:
            self.renderer.render_afterimage(
                screen,
                afterimage['x'],
                afterimage['y'],
                afterimage['pose'],
                afterimage['facing_right'],
                afterimage['alpha'],
                1.0,
                offset_x,
                offset_y
            )
            
        current_pose = self.animator.get_current_pose()
        
        if self.is_invincible and not self.is_dead:
            flash_interval = 5
            should_draw = int(self.invincible_timer / flash_interval) % 2 == 0
            if not should_draw:
                return
                
        self.renderer.render(
            screen,
            self.x + self.width // 2,
            self.y + self.height,
            current_pose,
            self.facing_right,
            255,
            1.0,
            offset_x,
            offset_y
        )
