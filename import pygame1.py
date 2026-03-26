import pygame
pygame.init()

screen = pygame.display.set_mode((550, 300))
pygame.display.set_caption("Текст в Pygame")

font = pygame.font.SysFont('Arial', 36)  
text_surface = font.render("ИЗВЕНИТЕЕЕ ЗА ОБОИИ", True, (255, 255, 255)) 
player_img = pygame.image.load('извените.jpg')
background_img = pygame.image.load('извените.jpg')




running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((0, 0, 0))  

   
    screen.blit(background_img,(0,0))
    screen.blit(text_surface, (250, 300)) 
    pygame.display.flip()

pygame.quit()
