import pygame
import os

from config import PLAYER_STATS, ENEMY_STATS, GRAVITY, DASH_SLOW_DOWN, window
# warrior (player/enemy) class
#Base class
class WarriorBase(pygame.sprite.Sprite):
    def __init__(self, character_type, x, y, scale, velocity):
        super().__init__()
        self.alive = True
        self.character_type = character_type
        self.velocity = velocity
        self.flip = False # use to flip img left and right
        self.direction = 1
        self.jump = False
        self.slide = False # dash power
        self.inAir = False
        self.vel_x = 0 # use for dash like 
        self.vel_y = 0 # use for jump like

        #animation var
        self.frameIndex = 0
        self.animation_list = [] # holds animation list of all animations
        self.update_time = pygame.time.get_ticks() # get our base time
        self.frameAction = 0
        
        # load all animation types for player and ai
        animation_types = ['Idle', 'Run', 'Jump', 'Death', 'Slide']
        for animation in animation_types:
            temp_list = [] #empty list
            # count the number of frames/img in this folder
            numOfFrames = len(os.listdir(f'img/{self.character_type}/{animation}')) # load animation types
            for i in range(numOfFrames):
                img = pygame.image.load(f'img/{self.character_type}/{animation}/{i}.png').convert_alpha() # load single image {i}
                # set scale of the image
                img = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
                # temp list store animations for a single type like running or shooting or death
                temp_list.append(img)# take the img and add it to the list
            self.animation_list.append(temp_list)
            
        self.image = self.animation_list[self.frameAction][self.frameIndex]
        # assign image to self.rect
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)    
        
        
        
    def update_animation(self):
        ANIMATION_COOLDOWN = 100
        #update image based on current frame\
        self.image = self.animation_list[self.frameAction][self.frameIndex]
        #check if enough time has past since we last updated 
        if pygame.time.get_ticks() - self.update_time > ANIMATION_COOLDOWN:
            self.update_time = pygame.time.get_ticks()
            self.frameIndex += 1# increase current frame for next image
            
        # if animation has run out start over from beginning
        if self.frameIndex >= len(self.animation_list[self.frameAction]): # check frame index agains current frame and total number of frames/images 
            self.frameIndex = 0 # start over 
            
    
    def update_action(self, newAction):
        #check if there is a new action
        if newAction != self.frameAction:
            self.frameAction = newAction
            # update animation settings
            self.frameIndex = 0
            self.update_time = pygame.time.get_ticks()
            
            
    def update(self):
        self.update_animation()
            
            
        
    # draw method
    def draw(self, surface):
        surface.blit(pygame.transform.flip(self.image, self.flip, False), self.rect)
        
        
        # dash trail
        if self.slide and self.vel_x != 0:
            # if the player slides we create after images
            for i in range(5):#draw 5 images
                # Calculate the img offset based oon the direction (negative for left) ,(positive for right)
                offset = (18 * (i + 1)) if self.direction < 0 else -(18 * (i + 1))  
                # calculate the opacity decrease for each trai (next image)
                opacity = 150 - (i * 20)
                # create a copy of image with alpha value now
                trail_img = self.image.copy() # copy image so we can draw it staggered
                trail_img.set_alpha(opacity)   
                # create a rect for the trail
                trail_rect = trail_img.get_rect()
                trail_rect.centerx = self.rect.centerx + offset # apply offset in x direction only
                trail_rect.centery = self.rect.centery
                # now let us draw the trail\\
                window.blit(pygame.transform.flip(trail_img, self.flip, False), trail_rect)
               
    
    # move method
    def movement(self, left, right, sprint):
        dx = 0
        dy = 0
        if left:
            dx = -self.velocity
            self.flip = True
            self.direction = -1
        if right:
            dx = self.velocity
            self.flip = False
            self.direction = 1
        if sprint:
            dx *= 3
            
        #apply jump 
        if self.jump and self.inAir == False:
            self.vel_y = -21# apply jump
            self.jump = False
            self.inAir = True
            
            
        # dash power
        if self.slide and self.vel_x == 0:
            if self.flip == True:
                self.vel_x = -25
            else:
                self.vel_x = 25
            self.slide = False
            
        
        # Apply deceleration
        if self.vel_x > 0:
            self.vel_x -= DASH_SLOW_DOWN # slow down to left
            if self.vel_x < 0: # prevent negative slide   
                self.vel_x = 0 # stop slow down effect
                self.slide = False
            else:
                self.slide = True
                
        if self.vel_x < 0:
            self.vel_x += DASH_SLOW_DOWN # slow down to right
            if self.vel_x > 0: # prevent negative slide   
                self.vel_x = 0 # stop slow down effect
                self.slide = False
            else:
                self.slide = True
                
        # end slide if velocity = 0
        if self.vel_x == 0 and self.slide:
            self.slide = False
            
        # apply gravity for player and ai
        self.vel_y += GRAVITY
        if self.vel_y > 10:
            self.vel_y = 20
        dy += self.vel_y # apply velocity when adding to dy or subtracting in vertical direction
        
        
        # create temp false bottom 
        #check for collision with fake floor
        if self.rect.bottom + dy > 400:
            dy = 400 - self.rect.bottom
            self.inAir = False # check if player can jump   
            
        
        dx += self.vel_x
        
        #update rect using dx
        self.rect.x += dx 
        self.rect.y += dy
        
        
class WarriorPlayer(WarriorBase):
    def __init__(self, x, y):
        stats = PLAYER_STATS["player"]
        super().__init__("player", x, y, stats["scale"], stats["velocity"])
        
        
        
#enemy class

class WarriorEnemy((WarriorBase)):
    def __init__(self, enemy_type, x, y):
        stats = ENEMY_STATS[enemy_type]
        super().__init__(enemy_type, x, y, stats["scale"], stats["velocity"])
        
        
    