import pygame

from code.Entity import Entity


class Enemy(Entity):
    def __init__(self, x, y, width=36, height=36):
        super().__init__(x, y, width, height, color=(255, 80, 80), speed=3)
        self.direction = 1

    def update(self, dt=1):
        self.rect.x += self.direction * self.speed * dt
        if self.rect.left <= 0 or self.rect.right >= 760:
            self.direction *= -1
        super().update(dt)

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        pygame.draw.circle(surface, (255, 255, 255), self.rect.center, 4)
