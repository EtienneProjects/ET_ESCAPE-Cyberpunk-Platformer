import pygame

import config
from config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, BLACK, window
from warrior import WarriorPlayer, WarriorEnemy
from sprite_group import enemy_group
from background import drawBackground
 
pygame.init()



# set Title
pygame.display.set_caption("ET_ESCAPE")

# Game clock
clock = pygame.time.Clock()

#create temp player object
player = WarriorPlayer(400, 300)
enemy1 = WarriorEnemy("enemy1", 1200, 600)
enemy2 = WarriorEnemy("enemy2", 700, 600)
enemy3 = WarriorEnemy("enemy3", 200, 600)

enemy_group.add(enemy1)
enemy_group.add(enemy2)
enemy_group.add(enemy3)



# _____ MAIN LOOP _____
#Game logic needs to run in loop at least once to work

running = True # Game exit var
while running:
    clock.tick(FPS)
    drawBackground()
    
    #update/draw player 
    player.update()
    player.draw(window)
    
    for enemy in enemy_group:
        enemy.update()
        enemy.draw(window)
        
   
    
    # update player action
    if player.alive:
        if player.slide and player.vel_x != 0:
            player.update_action(4)
        elif player.inAir:
            player.update_action(2)# jump and falling animation
        elif config.moving_left or config.moving_right:
            player.update_action(1)
        else:
            player.update_action(0)#idle
    
    
    
    player.movement(config.moving_left, config.moving_right, config.sprint_attack)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT: config.moving_left = True
            elif event.key == pygame.K_RIGHT: config.moving_right = True
            elif event.key == pygame.K_f: config.sprint_attack = True
            elif event.key == pygame.K_UP: player.jump = True
            elif event.key == pygame.K_DOWN: player.slide = True
                
            #esc button    
            elif event.key == pygame.K_ESCAPE:
                running = False
                
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT: config.moving_left = False
            elif event.key == pygame.K_RIGHT: config.moving_right = False
            elif event.key == pygame.K_f: config.sprint_attack = False
            
    
    pygame.display.update()
   
# make sure pygame quits after game is over 
pygame.quit()