#code for a game with a sprite moving randomly until it touches the edge and displays a game over message
import pygame
import random   
#initialize pygame
pygame.init()
#set up the game window
screen_width,screen_height=500,500
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Random Moving Sprite")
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
x,y=screen_width//2,screen_height//2
sprite_width,sprite_height=60,60
#control the speed
clock=pygame.time.Clock()
#game loop
done=False
while not done:
    #exit event
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    #move the sprite randomly
    x+=random.randint(-14,14)
    y+=random.randint(-14,14)
    #keep the sprite inside the screen
    x=min(max(0,x),screen_width-sprite_width)
    y=min(max(0,y),screen_height-sprite_height)
    #sprite touches the edges-display game over message and end game
    if x==0 or x==screen_width-sprite_width or y==0 or y==screen_height-sprite_height:
        #display game over message
        font=pygame.font.SysFont(None, 74)
        text=font.render("Game Over", True, (255, 0, 0))
        screen.blit(text, (screen_width//2 - text.get_width()//2, screen_height//2 - text.get_height()//2))
        pygame.display.flip()
        pygame.time.delay(2000)
        done=True

    #fill the background color
    screen.fill((0,178,130))
    #draw the sprite
    pygame.draw.rect(screen,current_color,(x,y,sprite_width,sprite_height))
    #update the display
    pygame.display.flip()
    #speed of the sprite
    clock.tick(90)
#close pygame
pygame.quit()

