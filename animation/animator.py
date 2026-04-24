import pygame
import math
from .animation_state import AnimationState
from .keyframes import StickFigureKeyframes, KeyFrame

class Animator:
    def __init__(self, entity_type: str = 'player'):
        self.entity_type = entity_type
        self.current_state = AnimationState.IDLE
        self.previous_state = AnimationState.IDLE
        
        self.current_frame_index = 0
        self.frame_timer = 0
        self.animation_finished = False
        
        self.animations = self._load_animations()
        self.current_keyframes = self.animations.get(self.current_state, [])
        
    def _load_animations(self) -> dict:
        animations = {}
        
        if self.entity_type == 'player':
            animations[AnimationState.IDLE] = StickFigureKeyframes.get_player_idle()
            animations[AnimationState.WALK] = StickFigureKeyframes.get_player_walk()
            animations[AnimationState.RUN] = StickFigureKeyframes.get_player_walk()
            animations[AnimationState.JUMP] = StickFigureKeyframes.get_player_jump()
            animations[AnimationState.FALL] = StickFigureKeyframes.get_player_jump()
            animations[AnimationState.ATTACK] = StickFigureKeyframes.get_player_attack()
            animations[AnimationState.HIT] = StickFigureKeyframes.get_player_hit()
            animations[AnimationState.DODGE] = StickFigureKeyframes.get_player_dodge()
            animations[AnimationState.DASH] = StickFigureKeyframes.get_player_dash()
            animations[AnimationState.DEAD] = StickFigureKeyframes.get_player_dead()
            animations[AnimationState.WINDUP] = StickFigureKeyframes.get_player_attack()
        else:
            animations[AnimationState.IDLE] = self._get_enemy_idle()
            animations[AnimationState.WALK] = StickFigureKeyframes.get_enemy_melee_walk()
            animations[AnimationState.RUN] = StickFigureKeyframes.get_enemy_melee_walk()
            animations[AnimationState.JUMP] = StickFigureKeyframes.get_player_jump()
            animations[AnimationState.FALL] = StickFigureKeyframes.get_player_jump()
            animations[AnimationState.ATTACK] = StickFigureKeyframes.get_player_attack()
            animations[AnimationState.HIT] = StickFigureKeyframes.get_player_hit()
            animations[AnimationState.DODGE] = StickFigureKeyframes.get_player_dodge()
            animations[AnimationState.DASH] = StickFigureKeyframes.get_player_dash()
            animations[AnimationState.DEAD] = StickFigureKeyframes.get_player_dead()
            animations[AnimationState.WINDUP] = StickFigureKeyframes.get_player_attack()
            
        return animations
    
    def _get_enemy_idle(self) -> list:
        if self.entity_type == 'melee':
            return StickFigureKeyframes.get_enemy_melee_idle()
        elif self.entity_type == 'ranged':
            return StickFigureKeyframes.get_enemy_ranged_idle()
        elif self.entity_type == 'heavy':
            return StickFigureKeyframes.get_enemy_heavy_idle()
        elif self.entity_type == 'hybrid':
            return StickFigureKeyframes.get_enemy_hybrid_idle()
        else:
            return StickFigureKeyframes.get_enemy_melee_idle()
        
    def change_state(self, new_state: AnimationState, force_reset: bool = False):
        if new_state == self.current_state and not force_reset:
            return
            
        self.previous_state = self.current_state
        self.current_state = new_state
        self.current_keyframes = self.animations.get(new_state, self.animations[AnimationState.IDLE])
        self.current_frame_index = 0
        self.frame_timer = 0
        self.animation_finished = False
        
    def update(self, delta_time: float):
        if not self.current_keyframes:
            return
            
        current_frame = self.current_keyframes[self.current_frame_index]
        self.frame_timer += delta_time
        
        if self.frame_timer >= current_frame.duration:
            self.frame_timer = 0
            self.current_frame_index += 1
            
            if self.current_frame_index >= len(self.current_keyframes):
                last_frame = self.current_keyframes[-1]
                if last_frame.is_loop:
                    for i, frame in enumerate(self.current_keyframes):
                        if frame.is_loop:
                            self.current_frame_index = i
                            break
                else:
                    self.current_frame_index = len(self.current_keyframes) - 1
                    self.animation_finished = True
                    
    def get_current_pose(self) -> dict:
        if not self.current_keyframes:
            return {}
            
        current_frame = self.current_keyframes[self.current_frame_index]
        
        if len(self.current_keyframes) == 1:
            return current_frame.body_pose.copy()
        
        if self.animation_finished:
            return current_frame.body_pose.copy()
        
        next_index = self.current_frame_index + 1
        is_last_frame = next_index >= len(self.current_keyframes)
        
        if is_last_frame:
            if current_frame.is_loop:
                loop_start_index = 0
                for i, frame in enumerate(self.current_keyframes):
                    if frame.is_loop:
                        loop_start_index = i
                        break
                next_frame = self.current_keyframes[loop_start_index]
            else:
                return current_frame.body_pose.copy()
        else:
            next_frame = self.current_keyframes[next_index]
        
        progress = self.frame_timer / max(current_frame.duration, 1)
        return self._interpolate_pose(current_frame.body_pose, next_frame.body_pose, progress)
    
    def _interpolate_pose(self, pose1: dict, pose2: dict, progress: float) -> dict:
        interpolated = {}
        for key in pose1:
            if key in pose2:
                interpolated[key] = pose1[key] + (pose2[key] - pose1[key]) * progress
            else:
                interpolated[key] = pose1[key]
        return interpolated
    
    def get_attack_box(self) -> dict:
        if not self.current_keyframes:
            return None
            
        current_frame = self.current_keyframes[self.current_frame_index]
        return current_frame.attack_box
    
    def is_finished(self) -> bool:
        return self.animation_finished
