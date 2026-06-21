#!/usr/bin/python
# -*- coding: utf-8 -*-
import sys

import pygame

from code.Const import MENU_OPTION, WIN_WIDTH, WINDOW_HEIGHT
from code.GameOver import GameOver
from code.Level import Level
from code.Menu import Menu


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WINDOW_HEIGHT))

    def run(self):
        while True:
            menu = Menu(self.window)
            menu_return = menu.run()

            if menu_return == MENU_OPTION[2]:
                pygame.quit()
                sys.exit()

            if menu_return == MENU_OPTION[0]:
                result = self._play_level('Level1')
                if result == 'EXIT':
                    pygame.quit()
                    sys.exit()
            elif menu_return == MENU_OPTION[1]:
                result = self._play_level('Level2')
                if result == 'EXIT':
                    pygame.quit()
                    sys.exit()

    def _play_level(self, level_name: str) -> str:
        while True:
            level = Level(self.window, level_name, '')
            result = level.run()

            if result == 'EXIT':
                return 'EXIT'
            if result == 'MENU':
                return 'MENU'
            if result == 'VICTORY':
                victory_screen = GameOver(self.window, victory=True)
                choice = victory_screen.run()
                if choice == 'EXIT':
                    return 'EXIT'
                if choice == 'MENU':
                    return 'MENU'
                if level_name == 'Level1':
                    level_name = 'Level2'
                    continue
                return 'MENU'
            if result == 'RETRY':
                continue
            return 'MENU'
