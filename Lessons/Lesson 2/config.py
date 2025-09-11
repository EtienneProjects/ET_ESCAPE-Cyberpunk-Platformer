# ____ GAME SETTINGS ____
import pygame

WINDOW_WIDTH = 1600
WINDOW_HEIGHT = 800
FPS = 60
GRAVITY = 0.75
DASH_SLOW_DOWN = 0.7

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# COLOUR VAR
BLACK = (0, 0, 0)
CAYAN = (0, 255, 255)

#player action var
moving_left = False
moving_right = False
sprint_attack = False


# player and AI STATS 
PLAYER_STATS = {
    "player": {"scale": 3, "velocity": 5}
}

ENEMY_STATS = {
    "enemy1":{"scale":3, "velocity": 5},
    "enemy2":{"scale":3, "velocity": 5},
    "enemy3":{"scale":3, "velocity": 5}
}