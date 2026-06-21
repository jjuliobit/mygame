import pygame

from code.Const import COLOR_GREEN, COLOR_WHITE


class HealthBar:
    @staticmethod
    def draw(
        surface: pygame.Surface,
        x: int,
        y: int,
        width: int,
        height: int,
        current_hp: int,
        max_hp: int,
        bg_color: tuple = (60, 60, 60),
        fg_color: tuple = COLOR_GREEN,
        border_color: tuple = COLOR_WHITE,
    ):
        if max_hp <= 0:
            return
        ratio = max(0, min(1, current_hp / max_hp))
        pygame.draw.rect(surface, bg_color, (x, y, width, height))
        pygame.draw.rect(surface, fg_color, (x, y, int(width * ratio), height))
        pygame.draw.rect(surface, border_color, (x, y, width, height), 1)
