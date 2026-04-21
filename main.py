import pygame
import sys
from settings import WIDTH, HEIGHT
from projectile import Projectile
from target import Target

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

projectile = Projectile(100, 500)
target = Target()

dragging = False
start_pos = (0, 0)
score = 0

font = pygame.font.SysFont(None, 36)

while True:
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            dragging = True
            start_pos = pygame.mouse.get_pos()

        if event.type == pygame.MOUSEBUTTONUP:
            dragging = False
            end_pos = pygame.mouse.get_pos()

            vx = (start_pos[0] - end_pos[0]) / 10
            vy = (start_pos[1] - end_pos[1]) / 10

            projectile = Projectile(100, 500)
            projectile.throw(vx, vy)

    # Draw aiming line
    if dragging:
        pygame.draw.line(screen, (0, 0, 0), start_pos, pygame.mouse.get_pos(), 2)

    projectile.update()

    # Collision
    if projectile.rect.colliderect(target.rect):
        score += 1
        target.reset()
        projectile.active = False

    projectile.draw(screen)
    target.draw(screen)

    # Score
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)