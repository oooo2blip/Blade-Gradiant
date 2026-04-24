from enum import Enum, auto

class AnimationState(Enum):
    IDLE = auto()
    WALK = auto()
    RUN = auto()
    JUMP = auto()
    FALL = auto()
    ATTACK = auto()
    HIT = auto()
    DODGE = auto()
    DASH = auto()
    DEAD = auto()
    WINDUP = auto()
