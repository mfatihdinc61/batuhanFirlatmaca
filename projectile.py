import pygame
import random
from settings import GRAVITY, THROWABLES

class Projectile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.type = random.choice(THROWABLES)

        # Load different images
        if self.type == "bottle":
            self.image = pygame.image.load("assets/bottle.png")
            self.image = pygame.transform.scale(self.image, (30, 60))
        elif self.type == "chair":
            self.image = pygame.image.load("assets/chair.png")
            self.image = pygame.transform.scale(self.image, (60, 60))

        self.rect = self.image.get_rect(center=(x, y))

        self.vx = 0
        self.vy = 0
        self.active = False

    def throw(self, vx, vy):
        self.vx = vx
        self.vy = vy
        self.active = True

    def update(self):
        if self.active:
            self.x += self.vx
            self.y += self.vy
            self.vy += GRAVITY
            self.rect.center = (self.x, self.y)

    def draw(self, screen):
        screen.blit(self.image, self.rect)