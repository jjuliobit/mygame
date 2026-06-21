import os

import pygame


def load_sprite_sheet(path: str, num_frames: int) -> list[pygame.Surface]:
    sheet = pygame.image.load(path).convert_alpha()
    frame_width = sheet.get_width() // num_frames
    frame_height = sheet.get_height()
    return [
        sheet.subsurface((i * frame_width, 0, frame_width, frame_height))
        for i in range(num_frames)
    ]


def load_frame_sequence(folder: str) -> list[pygame.Surface]:
    if not os.path.isdir(folder):
        return []
    files = sorted(
        f for f in os.listdir(folder)
        if f.lower().endswith('.png')
    )
    return [pygame.image.load(os.path.join(folder, f)).convert_alpha() for f in files]


class Animator:
    def __init__(self, animations: dict[str, list[pygame.Surface]], frame_duration: int = 6):
        self.animations = animations
        self.frame_duration = frame_duration
        self.state = next(iter(animations))
        self.frame_index = 0
        self.tick = 0
        self.finished = False

    def set_state(self, state: str, restart: bool = True):
        if state not in self.animations:
            return
        if self.state != state or restart:
            self.state = state
            self.frame_index = 0
            self.tick = 0
            self.finished = False

    def update(self) -> pygame.Surface:
        frames = self.animations[self.state]
        self.tick += 1
        if self.tick >= self.frame_duration:
            self.tick = 0
            if self.frame_index < len(frames) - 1:
                self.frame_index += 1
            else:
                self.finished = True
        return frames[self.frame_index]

    def reset(self):
        self.frame_index = 0
        self.tick = 0
        self.finished = False
