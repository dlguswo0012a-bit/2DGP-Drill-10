from pico2d import *

from boy import Boy
from grass import Grass
from bird import Bird
import game_world

import game_framework


boy = None

def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy
    global running

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    boy = Boy()
    game_world.add_object(boy, 1)

    birds = [Bird() for i in range(10)]
    game_world.add_objects(birds, 1)

def update():
    game_world.update()
    #delay(0.5) # 테스트를 위한 느린 업데이트(강제적 프레임 시간 증가 -> 프레임 드랍), 도착 시간은 동일함

def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

