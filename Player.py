import pygame
from pygame.examples.grid import TILE_SIZE

from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, sprite_dir = None):
        self.world_x = x
        self.world_y = y
        self.is_life = True
        self.width = TILE_SIZE
        self.heigh = TILE_SIZE

        self.vector_X = 0
        self.vector_Y = 0
        self.speed = 5
        self.gravity = 0.8
        self.jump_power = -15
        self.is_on_ground = False

        # REDAKTIROVAT NA ANIM!!!!!!!1!1111
        self.image = pygame.image.load('images/player.png')
        self.image = pygame.transform.scale(self.image, (self.width, self.heigh))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.world_x, self.world_y)

    def draw(self, screen, camera):
        screen_x, screen_y = camera.apply(self.world_x, self.world_y)
        screen.blit(self.image, self.rect)
