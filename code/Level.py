import pygame

from code.Const import FPS, WIN_WIDTH
from code.EntityFactory import EntityFactory
from code.GameOver import GameOver


class Level:
    def __init__(self, window, name: str, game_mode: str):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.clock = pygame.time.Clock()
        self.camera_x = 0.0
        self.prev_camera_x = 0.0

        data = EntityFactory.get_entity(name)
        self.backgrounds = data['backgrounds']
        self.decorations = data['decorations']
        self.enemies = data['enemies']
        self.player = data['player']
        self.level_width = data['level_width']

    def _update_camera(self):
        target = self.player.world_x - WIN_WIDTH // 3
        max_camera = max(0, self.level_width - WIN_WIDTH)
        self.camera_x = max(0, min(target, max_camera))

    def _process_combat(self):
        screen_x = int(self.player.world_x - self.camera_x)
        self.player.set_screen_position(screen_x, self.player.world_y)

        player_attack = self.player.get_attack_rect(self.camera_x)
        if player_attack and not self.player.attack_hit:
            for enemy in self.enemies:
                if not enemy.alive or enemy.is_dead:
                    continue
                enemy.set_screen_position(
                    int(enemy.world_x - self.camera_x),
                    enemy.world_y,
                )
                if player_attack.colliderect(enemy.get_body_rect()):
                    enemy.take_damage(self.player.attack_damage)
                    self.player.attack_hit = True
                    break

        for enemy in self.enemies:
            if not enemy.alive or enemy.is_dead:
                continue
            enemy_attack = enemy.get_attack_rect(self.camera_x)
            if enemy_attack and not enemy.attack_hit and enemy_attack.colliderect(self.player.get_body_rect()):
                self.player.take_damage(enemy.attack_damage)
                enemy.attack_hit = True

    def _all_enemies_defeated(self) -> bool:
        return all(not enemy.alive for enemy in self.enemies)

    def run(self) -> str:
        while True:
            scroll_delta = self.camera_x - self.prev_camera_x

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'EXIT'
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return 'MENU'
                    elif event.key in (pygame.K_SPACE, pygame.K_j):
                        self.player.attack()

            keys = pygame.key.get_pressed()
            self.player.update(keys, self.camera_x, self.level_width)

            for enemy in self.enemies:
                enemy.update(self.player, self.camera_x)

            self._update_camera()
            scroll_delta = self.camera_x - self.prev_camera_x

            for bg in self.backgrounds:
                bg.move(scroll_delta)

            self._process_combat()
            self.prev_camera_x = self.camera_x

            if self.player.is_dead and self.player.animator.finished:
                game_over = GameOver(self.window, victory=False)
                return game_over.run()

            if self._all_enemies_defeated():
                return 'VICTORY'

            for bg in self.backgrounds:
                bg.draw(self.window, self.camera_x)
            for decor in self.decorations:
                decor.draw(self.window, self.camera_x)
            for enemy in self.enemies:
                enemy.draw(self.window, self.camera_x)
            self.player.draw(self.window, self.camera_x)
            self.player.draw_hud(self.window)

            pygame.display.flip()
            self.clock.tick(FPS)

        return 'MENU'
