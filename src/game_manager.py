from .game import bird

Bird = bird.Bird

import pygame
from pygame.time import Clock
import neat
import os
import random

WIN_WIDTH = 500
WIN_HEIGHT = 800
FPS = 60

GAME_CLOCK = Clock()

PIPE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "pipe.png")))
BASE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "base.png")))
BG_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bg.png")))

def draw_window(win, dt: float, bird: bird.Bird):
    win.blit(BG_IMG, (0,0))
    bird.draw(win, dt)

    pygame.display.update()


def run():
    bird = Bird(200, 200)
    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

    run = True

    while run:
        dt = GAME_CLOCK.tick(FPS) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        
        bird.move()
        draw_window(win, dt, bird)

    pygame.quit()
    quit()