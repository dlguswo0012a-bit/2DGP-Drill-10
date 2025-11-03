from pico2d import *

import random
import game_world
import game_framework
from state_machine import StateMachine

TIME_PER_ACTION = 1 / 7 # 초당 7번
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
        self.bird.frame = (self.bird.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.bird.x += self.bird.dir * FLY_SPEED_PPS * game_framework.frame_time
        if self.bird.x < 25 or self.bird.x > 1600 - 25:
            self.bird.dir *= -1
            self.bird.face_dir = self.bird.dir

    def draw(self):
        if self.bird.face_dir == 1:  # right
            self.bird.image.clip_composite_draw(int(self.bird.frame) % 5 * 181, 338 - int(self.bird.frame) // 5 * 170, 181, 170, 0, '', self.bird.x, self.bird.y, 60,60)
        else:  # face_dir == -1: # left
            self.bird.image.clip_composite_draw(int(self.bird.frame) % 5 * 181, 338 - int(self.bird.frame) // 5 * 170, 181, 170, 0, 'h', self.bird.x, self.bird.y, 60,60)


class Bird:
    def __init__(self):
        self.x = random.randrange(25, 1600-25)
        self.y = random.randrange(400, 600-25)
        self.dir = random.choice([-1, 1])
        self.face_dir = self.dir
        self.frame = 0
        self.image = load_image('bird_animation.png')

        self.FLY=Fly(self)
        self.state_machine = StateMachine(self.FLY,{})

    def handle_event(self, event):
        self.state_machine.handle_state_event(('INPUT', event))

    def update(self):
       self.state_machine.update()

    def draw(self):
       self.state_machine.draw()


