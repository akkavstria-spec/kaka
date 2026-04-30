import sys

import pygame
import pygame_menu
from pytmx import load_pygame
from classes.settings import *
from classes.menu import main_menu
#settings

width, height = 480, 320
fps = 60
camera_x = 0
camera_y = 0
camera_speed = 2

pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Fistashki game")
clock = pygame.time.Clock()

#params

tmx_data = None

#menu

def menu():
    theme = pygame_menu.themes.THEME_DARK.copy()
    font = pygame_menu.font.FONT_FIRACODE
    theme.widget_font = font
    theme.title_bar_style = pygame_menu.widgets.MENUBAR_STYLE_UNDERLINE_TITLE

    menu = pygame_menu.Menu("Fistashki game", width, height, theme=theme)
    menu.add.button("Play", start_game)
    menu.add.button("About me", about_me)
    menu.add.button("Leaderboard", leaderboard)
    menu.add.button("Quit", quit)
    return menu

#functions

def start_game():
    global camera_x, camera_y
    load_map("map/fistashki_map.tmx")

    while True:
        clock.tick(fps)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            camera_x = max(0, camera_x - camera_speed)
        if keys[pygame.K_RIGHT]:
            camera_x = min(width, camera_x + camera_speed)
        draw_map()
def about_me():
    print("About the Fistashki game")
def leaderboard():
    pass
def load_map(path):
    global tmx_data
    try:
        tmx_data = load_pygame(path)
        print(f"Map loaded successfully: {tmx_data.width} к {tmx_data.height}")
    except Exception as error:
        print("Error loading map:", error)

def draw_map():
    screen.fill((46, 46, 46))

    tw = tmx_data.tilewidth
    th = tmx_data.tileheight

    for layer in tmx_data.visible_layers:
        if hasattr(layer, 'data'):
            for y in range(tmx_data.height):
                for x in range(tmx_data.width):
                    tileID = layer.data[y][x]
                    if tileID == 0:
                        continue
                    img = tmx_data.get_tile_image_by_gid(tileID)

                    pos_x = x*tw - camera_x
                    pos_y = y*th - camera_y

                    screen.blit(img, (pos_x, pos_y))
            for objgroup in tmx_data.objectgroups:
                for obj in objgroup:
                    pygame.draw.rect(screen, (255,215,0),
                                     (obj.x - camera_x, obj.y - camera_y,
                                      obj.width, obj.height), 2)
    pygame.display.update()


def main():
    if __name__ == "__main__":
        main_menu = menu()
        main_menu.mainloop(screen)

if __name__ == '__main__':
    main()