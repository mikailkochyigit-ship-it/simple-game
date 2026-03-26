import pygame
pygame.init()
screen = pygame.display.set_mode((1600,800))
screen.fill((250,250,255))
running = True
pygame.display.flip()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False