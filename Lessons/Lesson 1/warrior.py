import pygame

from config import PLAYER_STATS, ENEMY_STATS
# warrior (player/enemy) class
#Base class
class WarriorBase(pygame.sprite.Sprite):
    def __init__(self, character_type, x, y, scale, velocity):
        super().__init__()
        self.character_type = character_type
        self.velocity = velocity
        self.flip = False # use to flip img left and right
        self.directiom = 1
        
        img = pygame.image.load(f'img/{self.character_type}/Idle/0.png').convert_alpha()
        self.image = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
    # draw method
    def draw(self, surface):
        surface.blit(pygame.transform.flip(self.image, self.flip, False), self.rect)
        
    
    # move method
    def movement(self, left, right, sprint):
        dx = 0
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
        #update rect using dx
        self.rect.x += dx 
        
        
class WarriorPlayer(WarriorBase):
    def __init__(self, x, y):
        stats = PLAYER_STATS["player"]
        super().__init__("player", x, y, stats["scale"], stats["velocity"])
        
        
        
#enemy class

class WarriorEnemy((WarriorBase)):
    def __init__(self, enemy_type, x, y):
        stats = ENEMY_STATS[enemy_type]
        super().__init__(enemy_type, x, y, stats["scale"], stats["velocity"])
        
        
    