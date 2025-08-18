import pygame
import os

class Bird:
    IMGS = [
        pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bird1.png"))),
        pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bird2.png"))),
        pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "bird3.png")))
    ]
    
    MAX_ROTATION = 25
    ROT_VEL = 20
    ANIMATION_TIME = 5

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.tilt = 0
        self.tick_count = 0 
        self.vel = 0
        self.height = self.y
        self.img_count = 0
        self.img = self.IMGS[self.img_count]

    def jump(self):
        self.vel = -10.5
        self.tick_count = 0
        self.height = self.y

    def move(self):
        pass