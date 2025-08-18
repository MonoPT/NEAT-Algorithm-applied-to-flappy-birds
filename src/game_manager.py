from .game import bird

import pygame
import neat
import os
import random

WIN_WIDTH = 600
WIN_HEIGHT = 800

PIPE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "pipe.png")))
BASE_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "base.png")))
BG_IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bg.png")))


def run():
    
    print("Hello from game")