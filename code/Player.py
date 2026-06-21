import pygame

from code.Animation import Animator, load_sprite_sheet
from code.Const import (
    GROUND_Y,
    PLAYER_ATTACK_COOLDOWN,
    PLAYER_ATTACK_DAMAGE,
    PLAYER_MAX_HP,
    PLAYER_SPEED,
    WIN_WIDTH,
)
from code.Entity import Entity
from code.HealthBar import HealthBar


class Player(Entity):
    def __init__(self, world_x: int, world_y: int = GROUND_Y):
        super().__init__((world_x, world_y))
        self.name = 'Player'
        self.max_hp = PLAYER_MAX_HP
        self.hp = PLAYER_MAX_HP
        self.facing_right = True
        self.is_attacking = False
        self.attack_cooldown = 0
        self.attack_hit = False
        self.hurt_timer = 0
        self.is_dead = False

        animations = {
            'idle': load_sprite_sheet('./asset/player1/Owlet_Monster_Idle_4.png', 4),
            'walk': load_sprite_sheet('./asset/player1/Owlet_Monster_Walk_6.png', 6),
            'attack': load_sprite_sheet('./asset/player1/Owlet_Monster_Attack1_4.png', 4),
            'hurt': load_sprite_sheet('./asset/player1/Owlet_Monster_Hurt_4.png', 4),
            'death': load_sprite_sheet('./asset/player1/Owlet_Monster_Death_8.png', 8),
        }
        self.animator = Animator(animations, frame_duration=5)
        self.animator.set_state('idle')
        self._update_surface()

    def _update_surface(self):
        frame = self.animator.update()
        scale = 1.5
        size = (int(frame.get_width() * scale), int(frame.get_height() * scale))
        self.surf = pygame.transform.scale(frame, size)
        if not self.facing_right:
            self.surf = pygame.transform.flip(self.surf, True, False)

    def get_attack_rect(self, camera_x: float = 0) -> pygame.Rect | None:
        if not self.is_attacking or self.animator.frame_index < 1:
            return None
        screen_x = int(self.world_x - camera_x)
        self.set_screen_position(screen_x, self.world_y)
        body = self.get_body_rect()
        attack_width = 40
        attack_height = body.height
        if self.facing_right:
            return pygame.Rect(
                body.right,
                body.top,
                attack_width,
                attack_height,
            )
        return pygame.Rect(
            body.left - attack_width,
            body.top,
            attack_width,
            attack_height,
        )

    def take_damage(self, amount: int):
        if self.is_dead or self.hurt_timer > 0:
            return
        self.hp = max(0, self.hp - amount)
        self.hurt_timer = 30
        if self.hp <= 0:
            self.is_dead = True
            self.animator.set_state('death')
        else:
            self.animator.set_state('hurt')

    def attack(self):
        if self.is_dead or self.is_attacking or self.attack_cooldown > 0:
            return False
        self.is_attacking = True
        self.attack_hit = False
        self.attack_cooldown = PLAYER_ATTACK_COOLDOWN
        self.animator.set_state('attack')
        return True

    def move(self, scroll_delta: float = 0):
        pass

    def update(self, keys: pygame.key.ScancodeWrapper, camera_x: float, level_width: int):
        if self.is_dead:
            self._update_surface()
            if self.animator.finished:
                return
            return

        dx = 0
        moving = False
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -PLAYER_SPEED
            self.facing_right = False
            moving = True
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = PLAYER_SPEED
            self.facing_right = True
            moving = True

        if dx != 0:
            new_x = self.world_x + dx
            self.world_x = max(50, min(level_width - 50, new_x))

        screen_x = self.world_x - camera_x
        if screen_x < 80:
            self.world_x = camera_x + 80
        elif screen_x > WIN_WIDTH - 80:
            self.world_x = camera_x + WIN_WIDTH - 80

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        if self.hurt_timer > 0:
            self.hurt_timer -= 1
            if self.hurt_timer == 0 and not self.is_attacking:
                self.animator.set_state('idle' if not moving else 'walk')

        if self.is_attacking:
            if self.animator.finished:
                self.is_attacking = False
                self.animator.set_state('idle' if not moving else 'walk')
        elif self.hurt_timer == 0:
            if moving:
                self.animator.set_state('walk')
            else:
                self.animator.set_state('idle')

        self._update_surface()

    def draw(self, surface: pygame.Surface, camera_x: float):
        screen_x = int(self.world_x - camera_x)
        self.set_screen_position(screen_x, self.world_y)
        surface.blit(self.surf, self.rect)

    def draw_hud(self, surface: pygame.Surface):
        HealthBar.draw(surface, 10, 10, 120, 14, self.hp, self.max_hp)

    @property
    def attack_damage(self) -> int:
        return PLAYER_ATTACK_DAMAGE
