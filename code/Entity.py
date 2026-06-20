import pygame


class Entity:
    def __init__(self, x, y, width, height, color=(255, 255, 255), speed=5):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.speed = speed
        self.velocity = pygame.Vector2(0, 0)
        self.alive = True

    def update(self, dt=1):
        self.rect.x += self.velocity.x * dt
        self.rect.y += self.velocity.y * dt

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
