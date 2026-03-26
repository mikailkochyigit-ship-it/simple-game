import pygame as p

width = 1600
height = 800

winowsize=(width,height)
screen=p.display.set_mode(winowsize)
screen.fill((255,255,255))
p.display.flip()
color=(0,0,0)
running=True
drawing=False
radius=5

while running:
    for event in p.event.get():
        if event.type  == p.QUIT:
            running=False
        if event.type == p.MOUSEBUTTONDOWN:
            drawing=True
        if event.type == p.MOUSEBUTTONUP:
            drawing=False
        if event.type == p.KEYDOWN:
            if event.key == p.K_0:
                color = (0,0,0)
            elif event.key == p.K_1:
                color = (255,0,0)
            elif event.key == p.K_2:
                color = (0,255,0)
            elif event.key == p.K_3:
                color = (0,0,255)
            elif event.key == p.K_4:
                color = (255,255,0)
            elif event.key == p.K_5:
                color = (255,0,255)
            elif event.key == p.K_6:
                color = (255,255,255)
            elif event.key == p.K_z:
                radius+=1
            elif event.key == p.K_v:
                radius-=1
            elif event.key == p.K_e:
                color = (255,0,0)
    
    
    
    
    
    
    
    
    
    
    
    if drawing:
        mouse_pos = p.mouse.get_pos()
        p.draw.circle(screen,color , mouse_pos,radius)
        p.display.flip() 

    








p.quit()                   