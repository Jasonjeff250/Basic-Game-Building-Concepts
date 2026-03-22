import pygame
#set up the game window
pygame.init()
screen_width,screen_height=500,500
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Color changing sprite")#name of the game
#define the colors
colors={
    'red':pygame.Color('red'),
    'green':pygame.Color('green'),
    'blue':pygame.Color('blue'),
    'yellow':pygame.Color('yellow'),
    'white':pygame.Color('white'),
}
current_color=colors['white']
#setup the sprite
x,y=30,30
sprite_width,sprite_height=60,60
#control the speed
clock=pygame.time.Clock()
#game loop- display the screen until the user closes the game
done=False
while not done:
    #exit event-close the game
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    #check if the keys are pressed
    pressed=pygame.key.get_pressed()
    #check which key is being pressed
    if pressed[pygame.K_LEFT]:
        x=x-3
    if pressed[pygame.K_RIGHT]:
        x=x+3
    if pressed[pygame.K_UP]:
        y-=3
    if pressed[pygame.K_DOWN]:
        y+=3
    #keep the square inside the screen
    x=min(max(0,x),screen_width-sprite_width)
    y=min(max(0,y),screen_height-sprite_height)
    #sprite touches the edges-change color
    if x==0:
        #left edge
        current_color=colors["blue"]
    #right edge
    elif x==screen_width-sprite_width:
        current_color=colors["green"]
    #top edge
    elif y==0:
        current_color=colors["red"]
    #bottom edge
    elif y==screen_height-sprite_height:
        current_color=colors["yellow"]
    else:
        #not touching the edges
        current_color=colors["white"]
    #fill the background color
    screen.fill((0,178,130))
    #draw the sprite
    pygame.draw.rect(screen,current_color,(x,y,sprite_width,sprite_height))
    #update the display-show the sprite
    pygame.display.flip()
    #speed of the sprite
    clock.tick(90)
    #close pygame
pygame.quit()
