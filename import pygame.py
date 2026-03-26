import pygame as p
p.init()
background_img=p.image.load("фон.png")
screen = p.display.set_mode((background_img.get_width(),background_img.get_height()))
screen.fill((0,0,0))
sprite1=p.image.load("walk1.png")
sprite2=p.image.load("walk2.png")
sprite3=p.image.load("walk3.png")
sprite4=p.image.load("walk4.png")
sprite5=p.image.load("walk5.png")
sprite6=p.image.load("girl1.png")
sprite7=p.image.load("girl2.png")
sprite8=p.image.load("girl3.png")
sprite9=p.image.load("girl4.png")
sprite10=p.image.load("girl5.png")
pupsik1=p.image.load("run1.png")
pupsik2=p.image.load("run2.png")
pupsik3=p.image.load("run3.png")
pupsik4=p.image.load("vamp1.png")
pupsik5=p.image.load("vamp2.png")
pupsik6=p.image.load("vamp3.png")
block1=p.image.load("block.png")
block2=p.image.load("blockk.png")
block3=p.image.load("salam.png")
idle=p.image.load("idle.png")
idle1=p.image.load("idle2.png")
p.display.flip()
frames_gerl1_right=[p.image.load(f"walk{i}.png")for i in range(1,6)]
frames_gerl1_left=[p.image.load(f"girl{i}.png")for i in range(1,6)]
frames_gerl2_right=[p.image.load(f"run{i}.png")for i in range(1,4)]
frames_gerl2_left=[p.image.load(f"vamp{i}.png")for i in range(1,4)]
block_rect1 = block1.get_rect(center =(230,590))
block_rect2 = block2.get_rect(center =(850,760))
block_rect3 = block3.get_rect(center =(1520,590))
gerl1_rect = sprite1.get_rect(center =(100, block_rect1.top - sprite1.get_height()//2))
gerl2_rect = pupsik1.get_rect(center =(1000, block_rect3.top - pupsik1.get_height()//2))
current_frame_gerl1_r=0
current_frame_gerl2_r=0
current_frame_gerl1_l=0
current_frame_gerl2_l=0
current_frame2=0
current_frame3=0
running = True
going = False
speed=6
is_jumping=False
jumpinghomak=False
on_graund = True
homakcount=18
jump_count=18
gravity=1
garvityhomak=1
frame_speed = 0.2 
widh_gerl1 = frames_gerl1_right[0].get_width()
widh_gerl2 = frames_gerl2_right[0].get_width()
a=1500
b=477
x = 250
y = 480
g_l = False
g_r = False
g1_l = False
g1_r =False

while running:
   

    for event in p.event.get():
        if event.type  == p.QUIT:
            running=False
        if event.type == p.KEYUP:
            if event.key == p.K_a:
                g_l = False
            elif event.key == p.K_d:
                g_r = False
            
    keys = p.key.get_pressed()
    if keys[p.K_a]:
        if gerl1_rect.x > 0:
            gerl1_rect.x -= speed
            g_l = True
      
    if keys[p.K_d]:
        if widh_gerl1+x<1600:
            gerl1_rect.x += speed
            g_r = True
          
                
    if keys[p.K_w]:
        is_jumping=True

    if event.type == p.KEYUP:
            if event.key == p.K_LEFT:
                g1_l = False
            elif event.key == p.K_RIGHT:
                g1_r = False
    if keys[p.K_LEFT]:
        if  gerl2_rect.x> 0:
            gerl2_rect.x -= speed
            current_frame_gerl2_r +=frame_speed
            g1_l = True
        
    if keys[p.K_RIGHT]:
        if gerl2_rect.x<1600:
            gerl2_rect.x += speed
            current_frame_gerl2_l +=frame_speed
            g1_r=True
           

    if keys[p.K_UP]:
        jumpinghomak=True
    
    if is_jumping:
        gerl1_rect.y-=jump_count
        jump_count-=gravity
        if jump_count <-18:
            is_jumping=False
            jump_count=18
    if jumpinghomak:
        gerl2_rect.y-=homakcount
        homakcount-=garvityhomak
        if homakcount <-18:
            jumpinghomak=False
            homakcount=18         

    current_frame_gerl1_l += frame_speed
    if current_frame_gerl1_l >= len(frames_gerl1_left):
        current_frame_gerl1_l= 0
    screen.blit(background_img,(0,0))
    if g_l:
        screen.blit(frames_gerl1_left[int(current_frame_gerl1_l)], gerl1_rect)
    elif g_r:
        screen.blit(frames_gerl1_right[int(current_frame_gerl1_l)], gerl1_rect)
    else:
        screen.blit(idle, gerl1_rect)

    
    current_frame_gerl2_l+= frame_speed
    if current_frame_gerl2_l >= len(frames_gerl2_left):
        current_frame_gerl2_l= 0    
    if g1_l:
        screen.blit(frames_gerl2_left[int(current_frame_gerl2_l)], gerl2_rect)
    elif g1_r:
        screen.blit(frames_gerl2_right[int(current_frame_gerl2_l)], gerl2_rect)
    else:
        screen.blit(idle1, gerl2_rect) 


    screen.blit(block1,(block_rect1))
    screen.blit(block2,(block_rect2))
    screen.blit(block3,(block_rect3))
    if (gerl1_rect.x >0 and block_rect1.left > gerl1_rect.x) or (gerl1_rect.right> block_rect1.right and gerl1_rect.x< block_rect3.left) and gerl1_rect.bottom <= block_rect2.top and not is_jumping:
        on_graund = False
        gerl1_rect.y +=gravity+2

    if (gerl2_rect.x >0 and block_rect1.left > gerl2_rect.x) or (gerl2_rect.right> block_rect1.right and gerl2_rect.x< block_rect3.left) and gerl2_rect.bottom <= block_rect2.top and not is_jumping:
        on_graund = False
        gerl2_rect.y +=gravity+2

    p.display.flip()