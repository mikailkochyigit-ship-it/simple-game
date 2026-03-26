import pygame
import random

pygame.init()

width,height = 800,600
fps=60
ship_widht,ship_heigh=50,40
asteroid_widht,asteroid_height=50,50
white=(255,255,255)
black=(0,0,0)
red=(255,0,0)

screen=-pygame.display.set_mode((width,height))
pygame.display.set_caption("космичаская стрелка")

ship_image = pygame.su((ship_heigh,ship_widht))
ship_image.fill(white)

asteroid_image = pygame.surface((asteroid_height,asteroid_widht))
asteroid_image.fill(red)