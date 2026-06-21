import pygame

from code.Entity import Entity


class DecorativeObject(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(position)
        self.name = name
        self.surf = pygame.image.load(f'./asset/objects/{name}.png').convert_alpha()
        scale = 0.45
        size = (
            int(self.surf.get_width() * scale),
            int(self.surf.get_height() * scale),
        )
        self.surf = pygame.transform.scale(self.surf, size)

    def move(self, scroll_delta: float = 0):
        pass

    def draw(self, surface: pygame.Surface, camera_x: float):
        screen_x = int(self.world_x - camera_x)
        if screen_x < -self.surf.get_width() or screen_x > surface.get_width():
            return
        self.set_screen_position(screen_x, self.world_y)
        surface.blit(self.surf, self.rect)
