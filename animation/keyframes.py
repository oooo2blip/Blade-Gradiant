import math

class KeyFrame:
    def __init__(self, duration: int, body_pose: dict, attack_box: dict = None, is_loop: bool = False):
        self.duration = duration
        self.body_pose = body_pose
        self.attack_box = attack_box
        self.is_loop = is_loop


class StickFigureKeyframes:
    @staticmethod
    def get_player_idle():
        return [
            KeyFrame(20, {
                'torso_angle': 0, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.4, 'left_arm_length': 28,
                'right_arm_angle': 0.4, 'right_arm_length': 28,
                'left_leg_angle': -0.15, 'left_leg_length': 30,
                'right_leg_angle': 0.15, 'right_leg_length': 30,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.3, 'right_elbow_angle': -0.3,
            }),
            KeyFrame(15, {
                'torso_angle': 0.03, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.5, 'left_arm_length': 28,
                'right_arm_angle': 0.5, 'right_arm_length': 28,
                'left_leg_angle': -0.18, 'left_leg_length': 30,
                'right_leg_angle': 0.18, 'right_leg_length': 30,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.35, 'right_elbow_angle': -0.35,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_player_walk():
        return [
            KeyFrame(8, {
                'torso_angle': -0.15, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': 0.8, 'left_arm_length': 28,
                'right_arm_angle': -0.8, 'right_arm_length': 28,
                'left_leg_angle': -0.7, 'left_leg_length': 30,
                'right_leg_angle': 0.7, 'right_leg_length': 30,
                'left_knee_angle': 0.5, 'right_knee_angle': 0.4,
                'left_elbow_angle': -0.5, 'right_elbow_angle': 0.5,
            }),
            KeyFrame(8, {
                'torso_angle': 0.15, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.8, 'left_arm_length': 28,
                'right_arm_angle': 0.8, 'right_arm_length': 28,
                'left_leg_angle': 0.7, 'left_leg_length': 30,
                'right_leg_angle': -0.7, 'right_leg_length': 30,
                'left_knee_angle': 0.4, 'right_knee_angle': 0.5,
                'left_elbow_angle': 0.5, 'right_elbow_angle': -0.5,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_player_jump():
        return [
            KeyFrame(12, {
                'torso_angle': -0.2, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -1.8, 'left_arm_length': 28,
                'right_arm_angle': -1.8, 'right_arm_length': 28,
                'left_leg_angle': -1.0, 'left_leg_length': 30,
                'right_leg_angle': -1.0, 'right_leg_length': 30,
                'left_knee_angle': 0.8, 'right_knee_angle': 0.8,
                'left_elbow_angle': -0.8, 'right_elbow_angle': -0.8,
            }),
            KeyFrame(30, {
                'torso_angle': 0, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -1.2, 'left_arm_length': 28,
                'right_arm_angle': 1.2, 'right_arm_length': 28,
                'left_leg_angle': -0.5, 'left_leg_length': 30,
                'right_leg_angle': 0.5, 'right_leg_length': 30,
                'left_knee_angle': 0.3, 'right_knee_angle': 0.3,
                'left_elbow_angle': -0.3, 'right_elbow_angle': 0.3,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_player_attack():
        return [
            KeyFrame(5, {
                'torso_angle': -0.3, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.4, 'left_arm_length': 28,
                'right_arm_angle': 1.2, 'right_arm_length': 28,
                'left_leg_angle': -0.4, 'left_leg_length': 30,
                'right_leg_angle': 0.5, 'right_leg_length': 30,
                'left_knee_angle': 0.3, 'right_knee_angle': 0.2,
                'left_elbow_angle': 0, 'right_elbow_angle': 0.8,
            }),
            KeyFrame(4, {
                'torso_angle': 0.4, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.8, 'left_arm_length': 28,
                'right_arm_angle': 2.5, 'right_arm_length': 40,
                'left_leg_angle': -0.5, 'left_leg_length': 30,
                'right_leg_angle': 0.8, 'right_leg_length': 30,
                'left_knee_angle': 0.5, 'right_knee_angle': 0,
                'left_elbow_angle': 0.3, 'right_elbow_angle': 0,
            }, attack_box={'offset_x': 40, 'offset_y': -10, 'width': 70, 'height': 50}),
            KeyFrame(8, {
                'torso_angle': 0.2, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -0.5, 'left_arm_length': 28,
                'right_arm_angle': 1.5, 'right_arm_length': 28,
                'left_leg_angle': -0.25, 'left_leg_length': 30,
                'right_leg_angle': 0.3, 'right_leg_length': 30,
                'left_knee_angle': 0.2, 'right_knee_angle': 0,
                'left_elbow_angle': 0.2, 'right_elbow_angle': -0.3,
            }),
        ]
    
    @staticmethod
    def get_player_hit():
        return [
            KeyFrame(10, {
                'torso_angle': 0.6, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': 1.5, 'left_arm_length': 28,
                'right_arm_angle': 1.5, 'right_arm_length': 28,
                'left_leg_angle': 0.8, 'left_leg_length': 30,
                'right_leg_angle': 0.4, 'right_leg_length': 30,
                'left_knee_angle': 0.4, 'right_knee_angle': 0.5,
                'left_elbow_angle': -0.8, 'right_elbow_angle': -0.8,
            }),
            KeyFrame(15, {
                'torso_angle': 0.25, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': 0.8, 'left_arm_length': 28,
                'right_arm_angle': 0.8, 'right_arm_length': 28,
                'left_leg_angle': 0.35, 'left_leg_length': 30,
                'right_leg_angle': 0.15, 'right_leg_length': 30,
                'left_knee_angle': 0.2, 'right_knee_angle': 0.2,
                'left_elbow_angle': -0.3, 'right_elbow_angle': -0.3,
            }),
        ]
    
    @staticmethod
    def get_player_dodge():
        return [
            KeyFrame(15, {
                'torso_angle': -0.5, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -1.5, 'left_arm_length': 28,
                'right_arm_angle': -0.8, 'right_arm_length': 28,
                'left_leg_angle': -1.2, 'left_leg_length': 30,
                'right_leg_angle': -0.5, 'right_leg_length': 30,
                'left_knee_angle': 0.8, 'right_knee_angle': 0.5,
                'left_elbow_angle': -0.5, 'right_elbow_angle': -0.6,
            }),
        ]
    
    @staticmethod
    def get_player_dash():
        return [
            KeyFrame(10, {
                'torso_angle': 0.5, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': -2.2, 'left_arm_length': 28,
                'right_arm_angle': -2.2, 'right_arm_length': 28,
                'left_leg_angle': 0.4, 'left_leg_length': 30,
                'right_leg_angle': 0.4, 'right_leg_length': 30,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0, 'right_elbow_angle': 0,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_player_dead():
        return [
            KeyFrame(30, {
                'torso_angle': 1.5, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': 2.8, 'left_arm_length': 28,
                'right_arm_angle': -2.8, 'right_arm_length': 28,
                'left_leg_angle': 2.0, 'left_leg_length': 30,
                'right_leg_angle': -2.0, 'right_leg_length': 30,
                'left_knee_angle': 0.8, 'right_knee_angle': 0.8,
                'left_elbow_angle': 0.5, 'right_elbow_angle': 0.5,
            }),
            KeyFrame(60, {
                'torso_angle': 2.0, 'torso_length': 35,
                'head_radius': 12,
                'left_arm_angle': 3.2, 'left_arm_length': 28,
                'right_arm_angle': -3.2, 'right_arm_length': 28,
                'left_leg_angle': 2.5, 'left_leg_length': 30,
                'right_leg_angle': -2.5, 'right_leg_length': 30,
                'left_knee_angle': 1.0, 'right_knee_angle': 1.0,
                'left_elbow_angle': 0.7, 'right_elbow_angle': 0.7,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_enemy_melee_idle():
        return [
            KeyFrame(25, {
                'torso_angle': 0, 'torso_length': 30,
                'head_radius': 10,
                'left_arm_angle': -0.3, 'left_arm_length': 22,
                'right_arm_angle': 0.3, 'right_arm_length': 22,
                'left_leg_angle': -0.08, 'left_leg_length': 25,
                'right_leg_angle': 0.08, 'right_leg_length': 25,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.15, 'right_elbow_angle': -0.15,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_enemy_melee_walk():
        return [
            KeyFrame(10, {
                'torso_angle': -0.08, 'torso_length': 30,
                'head_radius': 10,
                'left_arm_angle': 0.5, 'left_arm_length': 22,
                'right_arm_angle': -0.5, 'right_arm_length': 22,
                'left_leg_angle': -0.4, 'left_leg_length': 25,
                'right_leg_angle': 0.4, 'right_leg_length': 25,
                'left_knee_angle': 0.25, 'right_knee_angle': 0.15,
                'left_elbow_angle': -0.25, 'right_elbow_angle': 0.25,
            }),
            KeyFrame(10, {
                'torso_angle': 0.08, 'torso_length': 30,
                'head_radius': 10,
                'left_arm_angle': -0.5, 'left_arm_length': 22,
                'right_arm_angle': 0.5, 'right_arm_length': 22,
                'left_leg_angle': 0.4, 'left_leg_length': 25,
                'right_leg_angle': -0.4, 'right_leg_length': 25,
                'left_knee_angle': 0.15, 'right_knee_angle': 0.25,
                'left_elbow_angle': 0.25, 'right_elbow_angle': -0.25,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_enemy_ranged_idle():
        return [
            KeyFrame(25, {
                'torso_angle': 0, 'torso_length': 32,
                'head_radius': 11,
                'left_arm_angle': -0.6, 'left_arm_length': 26,
                'right_arm_angle': 1.2, 'right_arm_length': 26,
                'left_leg_angle': -0.12, 'left_leg_length': 28,
                'right_leg_angle': 0.12, 'right_leg_length': 28,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.4, 'right_elbow_angle': -0.7,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_enemy_heavy_idle():
        return [
            KeyFrame(30, {
                'torso_angle': 0, 'torso_length': 45,
                'head_radius': 16,
                'left_arm_angle': -0.25, 'left_arm_length': 35,
                'right_arm_angle': 0.25, 'right_arm_length': 35,
                'left_leg_angle': -0.08, 'left_leg_length': 35,
                'right_leg_angle': 0.08, 'right_leg_length': 35,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.15, 'right_elbow_angle': -0.15,
            }, is_loop=True),
        ]
    
    @staticmethod
    def get_enemy_hybrid_idle():
        return [
            KeyFrame(22, {
                'torso_angle': 0, 'torso_length': 38,
                'head_radius': 13,
                'left_arm_angle': -0.4, 'left_arm_length': 30,
                'right_arm_angle': 0.6, 'right_arm_length': 30,
                'left_leg_angle': -0.1, 'left_leg_length': 32,
                'right_leg_angle': 0.1, 'right_leg_length': 32,
                'left_knee_angle': 0, 'right_knee_angle': 0,
                'left_elbow_angle': 0.25, 'right_elbow_angle': -0.35,
            }, is_loop=True),
        ]
