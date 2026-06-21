from abc import ABC, abstractmethod

import pygame


class Entity(ABC):
    def __init__(self, position: tuple):
        self.name = ""
        self.world_x = position[0]
        self.world_y = position[1]
        self.speed = 0
        self.surf: pygame.Surface | None = None
        self.rect = pygame.Rect(0, 0, 0, 0)

    def set_screen_position(self, screen_x: int, screen_y: int):
        if self.surf:
            self.rect = self.surf.get_rect()
            self.rect.midbottom = (screen_x, screen_y)

    def get_body_rect(self) -> pygame.Rect:
        body_width = 36
        body_height = 48
        return pygame.Rect(
            self.rect.centerx - body_width // 2,
            self.rect.bottom - body_height,
            body_width,
            body_height,
        )

    @abstractmethod
    def move(self, scroll_delta: float = 0):
        pass

    def draw(self, surface: pygame.Surface, camera_x: float):
        if self.surf:
            screen_x = int(self.world_x - camera_x)
            self.set_screen_position(screen_x, self.world_y)
            surface.blit(self.surf, self.rect)
