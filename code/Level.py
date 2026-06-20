import pygame

from code.Background import Background
from code.EntityFactory import EntityFactory


class Level:
    def __init__(self, width=800, height=480):
        self.width = width
        self.height = height
        self.background = Background(width, height)
        self.player = EntityFactory.create_player()
        self.enemies = [
            EntityFactory.create_enemy(520),
            EntityFactory.create_enemy(650),
        ]
        self.platforms = [
            pygame.Rect(0, 430, width, 50),
            pygame.Rect(180, 340, 180, 20),
            pygame.Rect(420, 270, 180, 20),
        ]

    def update(self, keys, dt=1):
        self.background.update(2)
        self.player.handle_input(keys)
        self.player.update(dt)

        for enemy in self.enemies:
            enemy.update(dt)

    def draw(self, surface):
        self.background.draw(surface)
        for platform in self.platforms:
            pygame.draw.rect(surface, (80, 50, 20), platform)
        self.player.draw(surface)
        for enemy in self.enemies:
            enemy.draw(surface)
