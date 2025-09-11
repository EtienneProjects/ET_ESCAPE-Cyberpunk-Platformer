import pygame

from config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, BLACK
from warrior import WarriorPlayer, WarriorEnemy

pygame.init()


window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
# set Title
pygame.display.set_caption("ET_ESCAPE")

# Game clock
clock = pygame.time.Clock()

#create temp player object
player = WarriorPlayer(400, 300)
enemy1 = WarriorEnemy("enemy1", 1200, 600)
enemy2 = WarriorEnemy("enemy2", 700, 600)
enemy3 = WarriorEnemy("enemy3", 200, 600)

#player action var
moving_left = False
moving_right = False
sprint_attack = False

# _____ MAIN LOOP _____
#Game logic needs to run in loop at least once to work

running = True # Game exit var
while running:
    clock.tick(FPS)
    window.fill(BLACK)
    
    player.draw(window)
    enemy1.draw(window)
    enemy2.draw(window)
    enemy3.draw(window)
    
    player.movement(moving_left, moving_right, sprint_attack)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                moving_left = True
            elif event.key == pygame.K_d:
                moving_right = True
            elif event.key == pygame.K_f:
                sprint_attack = True
                
            #esc button    
            elif event.key == pygame.K_ESCAPE:
                running = False
                
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                moving_left = False
            elif event.key == pygame.K_d:
                moving_right = False
            elif event.key == pygame.K_f:
                sprint_attack = False
    
    pygame.display.update()
   
# make sure pygame quits after game is over 
pygame.quit()