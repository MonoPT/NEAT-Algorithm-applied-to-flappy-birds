from .game import bird, pipe, base

Bird = bird.Bird
Pipe = pipe.Pipe
Base = base.Base

import pygame
from pygame.time import Clock
import neat
import os
import random

WIN_WIDTH = 500
WIN_HEIGHT = 800
FPS = 90

GAME_CLOCK = Clock()

BG_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bg.png")))

def draw_window(win, dt: float, bird: Bird, pipes: list[Pipe], base: Base):
    win.blit(BG_IMG, (0,0))
    bird.draw(win, dt)

    for pipe in pipes:
        pipe.draw(win)

    base.draw(win)

    pygame.display.update()


def run():
    bird = Bird(230, 350)
    base = Base(730)
    pipes = [Pipe(WIN_WIDTH + 100)]

    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

    score = 0
    run = True
    
    while run:
        add_pipe = False
        dt = GAME_CLOCK.tick(FPS) / 1000
        dt_mult = dt * 90
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        
        #bird.move()
        base.move(dt_mult)
        
        rem = []
        for pipe in pipes:
            if pipe.collide(bird):
                pass
            if pipe.x + pipe.PIPE_TOP.get_width() < 0:
                rem.append(pipe)

            if not pipe.passed and pipe.x < bird.x:
                pipe.passed = True
                add_pipe = True
            pipe.move(dt_mult)

        if add_pipe:
            score += 1
            pipes.append(Pipe(WIN_WIDTH + 100))
        
        for r in rem:
            pipes.remove(r)

        draw_window(win, dt, bird, pipes, base)

    pygame.quit()
    quit()