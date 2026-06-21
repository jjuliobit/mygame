import os

import pygame

from code.Animation import Animator, load_frame_sequence
from code.Const import (
    ENEMY_ATTACK_COOLDOWN,
    ENEMY_ATTACK_DAMAGE,
    ENEMY_ATTACK_RANGE,
    ENEMY_DETECT_RANGE,
    ENEMY_MAX_HP,
    ENEMY_SPEED,
    ENEMY_GROUND_Y,
)
from code.Entity import Entity
from code.HealthBar import HealthBar


class Enemy(Entity):
    ENEMY_ANIMATIONS = {
        'idle': 'Idle',
        'walk': 'Walking',
        'attack': 'Attacking',
        'hurt': 'Hurt',
        'death': 'Dying',
    }

    def __init__(self, enemy_type: int, world_x: int, world_y: int = ENEMY_GROUND_Y):
        super().__init__((world_x, world_y))
        self.enemy_type = enemy_type
        self.name = f'Enemy{enemy_type}'
        self.max_hp = ENEMY_MAX_HP
        self.hp = ENEMY_MAX_HP
        self.facing_right = False
        self.is_attacking = False
        self.attack_cooldown = 0
        self.attack_hit = False
        self.hurt_timer = 0
        self.is_dead = False
        self.remove_timer = 0
        self.alive = True

        base_path = f'./asset/enemies/{enemy_type}'
        animations = {}
        for state, folder in self.ENEMY_ANIMATIONS.items():
            animations[state] = load_frame_sequence(os.path.join(base_path, folder))

        if not animations['idle']:
            placeholder = pygame.Surface((48, 64), pygame.SRCALPHA)
            placeholder.fill((200, 50, 50))
            animations = {state: [placeholder] for state in self.ENEMY_ANIMATIONS}

        self.animator = Animator(animations, frame_duration=6)
        self.animator.set_state('idle')
        self._update_surface()

    def _update_surface(self):
        frame = self.animator.update()
        scale = 0.35
        size = (int(frame.get_width() * scale), int(frame.get_height() * scale))
        self.surf = pygame.transform.scale(frame, size)
        if not self.facing_right:
            self.surf = pygame.transform.flip(self.surf, True, False)

    def get_attack_rect(self, camera_x: float = 0) -> pygame.Rect | None:
        if not self.is_attacking or self.animator.frame_index < 2:
            return None
        screen_x = int(self.world_x - camera_x)
        self.set_screen_position(screen_x, self.world_y)
        body = self.get_body_rect()
        attack_width = 35
        attack_height = body.height
        if self.facing_right:
            return pygame.Rect(
                body.right - 5,
                body.top,
                attack_width,
                attack_height,
            )
        return pygame.Rect(
            body.left - attack_width + 5,
            body.top,
            attack_width,
            attack_height,
        )

    def take_damage(self, amount: int):
        if not self.alive or self.is_dead:
            return
        self.hp = max(0, self.hp - amount)
        self.hurt_timer = 20
        if self.hp <= 0:
            self.is_dead = True
            self.animator.set_state('death')
        else:
            self.is_attacking = False
            self.animator.set_state('hurt')

    def move(self, scroll_delta: float = 0):
        pass

    def update(self, player, camera_x: float):
        if not self.alive:
            return

        if self.is_dead:
            self._update_surface()
            if self.animator.finished:
                self.remove_timer += 1
                if self.remove_timer > 30:
                    self.alive = False
            return

        distance = abs(player.world_x - self.world_x)
        self.facing_right = player.world_x > self.world_x

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        if self.hurt_timer > 0:
            self.hurt_timer -= 1
            if self.hurt_timer == 0 and not self.is_attacking:
                self.animator.set_state('idle')

        if self.is_attacking:
            if self.animator.finished:
                self.is_attacking = False
                self.animator.set_state('idle')
        elif distance <= ENEMY_ATTACK_RANGE and self.attack_cooldown == 0:
            self.is_attacking = True
            self.attack_hit = False
            self.attack_cooldown = ENEMY_ATTACK_COOLDOWN
            self.animator.set_state('attack')
        elif distance <= ENEMY_DETECT_RANGE:
            direction = 1 if player.world_x > self.world_x else -1
            if distance > ENEMY_ATTACK_RANGE + 10:
                self.world_x += direction * ENEMY_SPEED
            self.animator.set_state('walk')
        else:
            self.animator.set_state('idle')

        self._update_surface()

    def draw(self, surface: pygame.Surface, camera_x: float):
        if not self.alive:
            return
        screen_x = int(self.world_x - camera_x)
        if screen_x < -100 or screen_x > surface.get_width() + 100:
            return
        self.set_screen_position(screen_x, self.world_y)
        surface.blit(self.surf, self.rect)

        bar_width = 40
        bar_x = self.rect.centerx - bar_width // 2
        bar_y = self.rect.top - 10
        HealthBar.draw(surface, bar_x, bar_y, bar_width, 5, self.hp, self.max_hp)

    @property
    def attack_damage(self) -> int:
        return ENEMY_ATTACK_DAMAGE
