import pygame_menu
from classes.settings import HEIGHT, WIDTH

def main_menu(start_game_callback):
    theme = pygame_menu.themes.THEME_GREEN
    theme.title_bar_style = pygame_menu.widgets.MENUBAR_STYLE_TITLE_ONLY_DIAGONAL

    # theme.title_font = pygame_menu.font.FONT_HELVETICA
    # theme.widget_font = pygame_menu.font.FONT_HELVETICA
    theme.title_font_size = 60

    menu = pygame_menu.Menu("fistashki game", WIDTH, HEIGHT, theme=theme)

    menu.add.button("play", start_game_callback)

    menu.add.button("quit", quit)

    return menu