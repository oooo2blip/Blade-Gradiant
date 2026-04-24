import pygame
import math

class StickFigureRenderer:
    def __init__(self, settings):
        self.settings = settings
        self.line_width = 3
        self.color = settings.COLORS['BLACK']
        
    def render(self, screen, x: float, y: float, pose: dict, facing_right: bool = True, 
               alpha: int = 255, scale: float = 1.0, offset_x: int = 0, offset_y: int = 0):
        
        draw_x = int(x - offset_x)
        draw_y = int(y - offset_y)
        
        hip_x = draw_x
        hip_y = draw_y
        
        torso_angle = pose.get('torso_angle', 0)
        if not facing_right:
            torso_angle = -torso_angle
            
        torso_length = pose.get('torso_length', 35) * scale
        
        shoulder_x = hip_x + math.sin(torso_angle) * torso_length
        shoulder_y = hip_y - math.cos(torso_angle) * torso_length
        
        head_radius = pose.get('head_radius', 12) * scale
        head_center_x = shoulder_x + math.sin(torso_angle) * head_radius * 0.5
        head_center_y = shoulder_y - math.cos(torso_angle) * head_radius * 0.5
        
        self._draw_limb(screen, hip_x, hip_y, shoulder_x, shoulder_y, alpha, scale)
        self._draw_head(screen, head_center_x, head_center_y, head_radius, alpha)
        
        left_arm_angle = pose.get('left_arm_angle', 0)
        left_elbow_angle = pose.get('left_elbow_angle', 0)
        left_arm_length = pose.get('left_arm_length', 28) * scale
        
        if not facing_right:
            left_arm_angle = -left_arm_angle
            left_elbow_angle = -left_elbow_angle
            
        total_arm_angle = torso_angle + left_arm_angle
        elbow_x = shoulder_x + math.sin(total_arm_angle) * left_arm_length * 0.5
        elbow_y = shoulder_y - math.cos(total_arm_angle) * left_arm_length * 0.5
        
        hand_angle = total_arm_angle + left_elbow_angle
        hand_x = elbow_x + math.sin(hand_angle) * left_arm_length * 0.5
        hand_y = elbow_y - math.cos(hand_angle) * left_arm_length * 0.5
        
        self._draw_limb(screen, shoulder_x, shoulder_y, elbow_x, elbow_y, alpha, scale)
        self._draw_limb(screen, elbow_x, elbow_y, hand_x, hand_y, alpha, scale)
        
        right_arm_angle = pose.get('right_arm_angle', 0)
        right_elbow_angle = pose.get('right_elbow_angle', 0)
        right_arm_length = pose.get('right_arm_length', 28) * scale
        
        if not facing_right:
            right_arm_angle = -right_arm_angle
            right_elbow_angle = -right_elbow_angle
            
        total_right_arm_angle = torso_angle + right_arm_angle
        right_elbow_x = shoulder_x + math.sin(total_right_arm_angle) * right_arm_length * 0.5
        right_elbow_y = shoulder_y - math.cos(total_right_arm_angle) * right_arm_length * 0.5
        
        right_hand_angle = total_right_arm_angle + right_elbow_angle
        right_hand_x = right_elbow_x + math.sin(right_hand_angle) * right_arm_length * 0.5
        right_hand_y = right_elbow_y - math.cos(right_hand_angle) * right_arm_length * 0.5
        
        self._draw_limb(screen, shoulder_x, shoulder_y, right_elbow_x, right_elbow_y, alpha, scale)
        self._draw_limb(screen, right_elbow_x, right_elbow_y, right_hand_x, right_hand_y, alpha, scale)
        
        left_leg_angle = pose.get('left_leg_angle', 0)
        left_knee_angle = pose.get('left_knee_angle', 0)
        left_leg_length = pose.get('left_leg_length', 30) * scale
        
        if not facing_right:
            left_leg_angle = -left_leg_angle
            left_knee_angle = -left_knee_angle
            
        total_left_leg_angle = torso_angle + left_leg_angle
        knee_x = hip_x + math.sin(total_left_leg_angle) * left_leg_length * 0.5
        knee_y = hip_y - math.cos(total_left_leg_angle) * left_leg_length * 0.5
        
        foot_angle = total_left_leg_angle + left_knee_angle
        foot_x = knee_x + math.sin(foot_angle) * left_leg_length * 0.5
        foot_y = knee_y - math.cos(foot_angle) * left_leg_length * 0.5
        
        self._draw_limb(screen, hip_x, hip_y, knee_x, knee_y, alpha, scale)
        self._draw_limb(screen, knee_x, knee_y, foot_x, foot_y, alpha, scale)
        
        right_leg_angle = pose.get('right_leg_angle', 0)
        right_knee_angle = pose.get('right_knee_angle', 0)
        right_leg_length = pose.get('right_leg_length', 30) * scale
        
        if not facing_right:
            right_leg_angle = -right_leg_angle
            right_knee_angle = -right_knee_angle
            
        total_right_leg_angle = torso_angle + right_leg_angle
        right_knee_x = hip_x + math.sin(total_right_leg_angle) * right_leg_length * 0.5
        right_knee_y = hip_y - math.cos(total_right_leg_angle) * right_leg_length * 0.5
        
        right_foot_angle = total_right_leg_angle + right_knee_angle
        right_foot_x = right_knee_x + math.sin(right_foot_angle) * right_leg_length * 0.5
        right_foot_y = right_knee_y - math.cos(right_foot_angle) * right_leg_length * 0.5
        
        self._draw_limb(screen, hip_x, hip_y, right_knee_x, right_knee_y, alpha, scale)
        self._draw_limb(screen, right_knee_x, right_knee_y, right_foot_x, right_foot_y, alpha, scale)
        
    def _draw_limb(self, screen, x1: float, y1: float, x2: float, y2: float, alpha: int, scale: float):
        width = int(self.line_width * scale)
        
        if alpha >= 255:
            pygame.draw.line(screen, self.color, (int(x1), int(y1)), (int(x2), int(y2)), width)
        else:
            temp_surface = pygame.Surface((abs(int(x2 - x1)) + width * 2, abs(int(y2 - y1)) + width * 2), pygame.SRCALPHA)
            temp_surface.set_alpha(alpha)
            
            min_x = min(int(x1), int(x2)) - width
            min_y = min(int(y1), int(y2)) - width
            
            draw_x1 = int(x1) - min_x
            draw_y1 = int(y1) - min_y
            draw_x2 = int(x2) - min_x
            draw_y2 = int(y2) - min_y
            
            pygame.draw.line(temp_surface, self.color, (draw_x1, draw_y1), (draw_x2, draw_y2), width)
            screen.blit(temp_surface, (min_x, min_y))
            
    def _draw_head(self, screen, x: float, y: float, radius: float, alpha: int):
        if alpha >= 255:
            pygame.draw.circle(screen, self.color, (int(x), int(y)), int(radius), int(self.line_width))
        else:
            diameter = int(radius * 2) + self.line_width * 2
            temp_surface = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
            temp_surface.set_alpha(alpha)
            
            center = diameter // 2
            pygame.draw.circle(temp_surface, self.color, (center, center), int(radius), int(self.line_width))
            screen.blit(temp_surface, (int(x) - center, int(y) - center))
            
    def render_afterimage(self, screen, x: float, y: float, pose: dict, facing_right: bool,
                          alpha: int, scale: float, offset_x: int = 0, offset_y: int = 0):
        original_color = self.color
        self.color = (150, 150, 150)
        self.render(screen, x, y, pose, facing_right, alpha, scale * 0.95, offset_x, offset_y)
        self.color = original_color
