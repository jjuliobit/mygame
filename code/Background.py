import pygame

from code.Const import WIN_WIDTH, ENTITY_SPEED
from code.Entity import Entity


class Background(Entity):
    def __init__(self, name: str, max_layer_speed: int = 4):
        super().__init__((0, 0))
        self.name = name
        self.surf = pygame.image.load(f'./asset/backgrounds/{name}.png').convert_alpha()
        self.tile_width = self.surf.get_width()
        self.layer_speed = ENTITY_SPEED.get(self.name, 0)
        self.max_layer_speed = max_layer_speed

    def move(self, scroll_delta: float = 0):
        pass

    def draw(self, surface: pygame.Surface, camera_x: float = 0):
        if self.max_layer_speed > 0:
            factor = self.layer_speed / self.max_layer_speed
        else:
            factor = 0
        total_offset = -camera_x * factor

        start_x = total_offset % self.tile_width
        if start_x > 0:
            start_x -= self.tile_width

        x = start_x
        while x < WIN_WIDTH:
            surface.blit(self.surf, (int(x), 0))
            x += self.tile_width
