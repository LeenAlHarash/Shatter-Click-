import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Window Test")
clock = pygame.time.Clock()

bg = (50, 50, 80)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(bg)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()