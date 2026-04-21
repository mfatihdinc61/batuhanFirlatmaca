import pygame
import random

class Target:
    def __init__(self):
        self.image = pygame.image.load("assets/person.png")
        self.image = pygame.transform.scale(self.image, (80, 140))
        self.rect = self.image.get_rect()
        self.reset()

    def reset(self):
        self.rect.x = random.randint(500, 700)
        self.rect.y = random.randint(350, 450)

    def draw(self, screen):
        screen.blit(self.image, self.rect)