import pygame
from classes.settings import WIDTH, HEIGHT

class Camera:
    def __init__(self):
        self.camera_x = 0
        self.camera_y = 0
        self.camera_speed = 10

    def apply(self, x, y): #преобразовывает глобальные координаты в экранные
        return x - self.camera_x, y-self.camera_y

    def move(self, dx, dy, map_width, map_height):
        self.camera_x = max(0, min(self.camera_x+dx, map_width - WIDTH))
        self.camera_y = max(0, min(self.camera_y + dy, map_height -HEIGHT))

    def get_visible_range(self, tw, th, map_w, map_h):
        start_x = max(0, self.camera_x // tw - 1)
        end_x = min(map_w, (self.camera_x + WIDTH) // tw + 2)
        start_y = max(0, self.camera_y // th - 1)
        end_y = min(map_h, (self.camera_x + HEIGHT) // th + 2)
        return start_x, end_x, start_y, end_y

    def camera_movement(self, keys):
        if keys[pygame.K_LEFT]:
            self.camera_x = max(0, self.camera_x - self.camera_speed)
        if keys[pygame.K_RIGHT]:
            self.camera_x = min( WIDTH, self.camera_x + self.camera_speed)
