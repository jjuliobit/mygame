import pygame

from code.Const import COLOR_ORANGE, COLOR_WHITE, COLOR_GREEN, WIN_WIDTH, WINDOW_HEIGHT


class GameOver:
    def __init__(self, window: pygame.Surface, victory: bool = False):
        self.window = window
        self.victory = victory

    def run(self) -> str:
        option = 0
        if self.victory:
            options = ['CONTINUAR', 'MENU']
        else:
            options = ['RETRY', 'MENU']
        title = 'VITORIA!' if self.victory else 'GAME OVER'
        title_color = COLOR_GREEN if self.victory else COLOR_ORANGE

        while True:
            self.window.fill((20, 20, 30))
            self._draw_text(40, title, title_color, (WIN_WIDTH / 2, 90))

            if self.victory:
                self._draw_text(18, 'Fase concluida!', COLOR_WHITE, (WIN_WIDTH / 2, 140))
            else:
                self._draw_text(18, 'Voce foi derrotado!', COLOR_WHITE, (WIN_WIDTH / 2, 140))

            for i, text in enumerate(options):
                color = COLOR_GREEN if i == option else COLOR_WHITE
                self._draw_text(22, text, color, (WIN_WIDTH / 2, 200 + 30 * i))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'EXIT'
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        option = (option - 1) % len(options)
                    elif event.key == pygame.K_DOWN:
                        option = (option + 1) % len(options)
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        return options[option]

    def _draw_text(self, size: int, text: str, color: tuple, center: tuple):
        font = pygame.font.SysFont('Lucida Sans Typewriter', size)
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=center)
        self.window.blit(surf, rect)
