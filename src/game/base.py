import pygame
import os

class Base:
    IMG = pygame.transform.scale2x(pygame.image.load(os.path.join("src/game/assets", "base.png")))
    VEL = 5
    WIDTH = IMG.get_width()

    def __init__(self, y):
        self.y = y
        self.x1 = 0
        self.x2 = self.WIDTH

    def move(self, dt: float):
        self.x1 -= self.VEL * dt
        self.x2 -= self.VEL * dt

        if self.x1 + self.WIDTH < 0:
            self.x1 = self.x2 + self.WIDTH
        
        if self.x2 + self.WIDTH < 0:
            self.x2 = self.x1 + self.WIDTH

    def draw(self, win):
        win.blit(self.IMG, (self.x1, self.y))
        win.blit(self.IMG, (self.x2, self.y))