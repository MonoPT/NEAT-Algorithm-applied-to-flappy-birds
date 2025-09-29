from .game import bird, pipe, base

Bird = bird.Bird
Pipe = pipe.Pipe
Base = base.Base

import pygame
from pygame.time import Clock
import neat
import os
import random

pygame.font.init()

STAT_FONT = pygame.font.SysFont("comicsans", 30)

WIN_WIDTH = 500
WIN_HEIGHT = 800
FPS = 90
GEN = 0

GAME_CLOCK = Clock()

BG_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bg.png")))

def draw_window(win, dt: float, birds: list[Bird], pipes: list[Pipe], base: Base, score):
    win.blit(BG_IMG, (0,0))
    
    for bird in birds:
        bird.draw(win, dt)

    for pipe in pipes:
        pipe.draw(win)

    text = STAT_FONT.render("Score: " + str(score), 1, (255, 255, 255))
    win.blit(text, (WIN_WIDTH - 10 - text.get_width(), 10))

    text = STAT_FONT.render("Gen: " + str(GEN), 1, (255, 255, 255))
    win.blit(text, (10, 10))

    base.draw(win)

    pygame.display.update()


def main(genomes, config):
    global GEN

    nets = []
    ge = []
    birds: list[Bird] = []

    for _, g in genomes:
        net = neat.nn.FeedForwardNetwork.create(g, config)
        nets.append(net)
        birds.append(Bird(230, 350))
        g.fitness = 0
        ge.append(g)

    GEN += 1
    base = Base(730)
    pipes = [Pipe(WIN_WIDTH + 100)]

    win = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))

    score = 0
    run = True
    
    while run:
        add_pipe = False
        dt = GAME_CLOCK.tick(FPS) / 1000
        dt_mult = dt * 55
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                quit()
        
        pipe_ind = 0
        if len(birds) > 0:
            if len(pipes) > 1 and birds[0].x > pipes[0].x + pipes[0].PIPE_TOP.get_width():
                pipe_ind = 1
        else:
            run = False
            break


        for x, bird in enumerate(birds):
            bird.move()
            ge[x].fitness += 0.1

            output = nets[x].activate((bird.y, abs(bird.y - pipes[pipe_ind].height), abs(bird.y - pipes[pipe_ind].bottom)))

            if output[0] > 0.5:
                bird.jump()

        base.move(dt_mult)
        
        rem = []
        for pipe in pipes:
            for x, bird in enumerate(birds):
                if pipe.collide(bird):
                    ge[x].fitness -= 1
                    birds.pop(x)
                    nets.pop(x)
                    ge.pop(x)

                if not pipe.passed and pipe.x < bird.x:
                    pipe.passed = True
                    add_pipe = True

            if pipe.x + pipe.PIPE_TOP.get_width() < 0:
                rem.append(pipe)

            pipe.move(dt_mult)

        if add_pipe:
            score += 1

            for g in ge:
                g.fitness += 5

            pipes.append(Pipe(WIN_WIDTH + 100))
        
        for r in rem:
            pipes.remove(r)

        for x, bird in enumerate(birds):
            if bird.y + bird.img.get_height() >= 730 or bird.y < 0:
                birds.pop(x)
                nets.pop(x)
                ge.pop(x)

        draw_window(win, dt, birds, pipes, base, score)
