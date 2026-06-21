# colors
COLOR_ORANGE = (255, 128, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GREEN = (0, 255, 0)
COLOR_RED = (200, 40, 40)
COLOR_BLACK = (0, 0, 0)

# sizes
WIN_WIDTH = 576
WINDOW_HEIGHT = 324
FPS = 60

# text
TEXT_FIRST = "Jogo do Julio "

# menu options
MENU_OPTION = (
    'NEW GAME 1P',
    'NEW GAME 2P',
    'EXIT'
)

# gameplay
GROUND_Y = 260
ENEMY_GROUND_Y = GROUND_Y + 45
PLAYER_SPEED = 3
PLAYER_MAX_HP = 100
PLAYER_ATTACK_DAMAGE = 25
PLAYER_ATTACK_COOLDOWN = 30

ENEMY_MAX_HP = 60
ENEMY_ATTACK_DAMAGE = 10
ENEMY_ATTACK_RANGE = 55
ENEMY_DETECT_RANGE = 200
ENEMY_SPEED = 1.5
ENEMY_ATTACK_COOLDOWN = 60

PARALLAX_BASE_SPEED = 0.4

ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 1,
    'Level1Bg2': 2,
    'Level1Bg3': 3,
    'Level1Bg4': 4,
    'Level2Bg0': 0,
    'Level2Bg1': 1,
    'Level2Bg2': 2,
    'Level2Bg3': 3,
    'ice_rock1': 2,
    'ice_rock2': 2,
    'ice_rock3': 3,
    'ice_rock4': 3,
    'ice_rock5': 4,
    'cave_rock1': 2,
    'cave_rock2': 2,
    'cave_rock3': 3,
    'cave_rock4': 3,
    'cave_rock5': 4,
}

LEVEL_CONFIG = {
    'Level1': {
        'bg_prefix': 'Level1Bg',
        'bg_layers': 5,
        'decor_prefix': 'ice_rock',
        'decor_positions': [
            (180, GROUND_Y), (320, GROUND_Y), (480, GROUND_Y), (620, GROUND_Y),
            (780, GROUND_Y), (950, GROUND_Y), (1100, GROUND_Y), (1280, GROUND_Y),
            (1450, GROUND_Y), (1620, GROUND_Y),
        ],
        'decor_variants': [3, 4, 5, 3, 5, 4, 3, 5, 4, 3],
        'enemy_type': 1,
        'enemy_positions': [450, 720, 980, 1250, 1520],
        'level_width': 2000,
    },
    'Level2': {
        'bg_prefix': 'Level2Bg',
        'bg_layers': 4,
        'decor_prefix': 'cave_rock',
        'decor_positions': [
            (200, GROUND_Y), (380, GROUND_Y), (550, GROUND_Y), (730, GROUND_Y),
            (900, GROUND_Y), (1080, GROUND_Y), (1260, GROUND_Y), (1440, GROUND_Y),
            (1620, GROUND_Y), (1800, GROUND_Y),
        ],
        'decor_variants': [3, 4, 5, 2, 5, 3, 4, 5, 3, 4],
        'enemy_type': 2,
        'enemy_positions': [500, 800, 1050, 1350, 1650, 1900],
        'level_width': 2200,
    },
}
