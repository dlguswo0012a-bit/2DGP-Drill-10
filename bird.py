from pico2d import *

import game_world
import game_framework
from state_machine import StateMachine

TIME_PER_ACTION = 1/6 # 초당 6번
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14

PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
FLY_SPEED_KMPH = 50.0  # Km / Hour
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

class Fly:
    def __init__(self, bird):
        self.bird = bird
    def enter(self, e):
        pass

    def exit(self, e):
        pass

    def do(self):
        pass
    def draw(self):
        pass

class Bird:
    def __init__(self):
        pass
    def update(self):
        pass

    def draw(self):
        pass


