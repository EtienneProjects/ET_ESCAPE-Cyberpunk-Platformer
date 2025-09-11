import pygame
import config
def drawBackground():
    
    config.window.fill(config.BLACK)
    pygame.draw.line(config.window, config.CAYAN, (0, 400), (config.WINDOW_WIDTH, 400))