from code.Background import Background
from code.Const import GROUND_Y, LEVEL_CONFIG
from code.DecorativeObject import DecorativeObject
from code.Enemy import Enemy
from code.Player import Player


class EntityFactory:

    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
        match entity_name:
            case 'Level1Bg':
                return EntityFactory._create_backgrounds('Level1')
            case 'Level2Bg':
                return EntityFactory._create_backgrounds('Level2')
            case 'Level1':
                return EntityFactory._create_level_entities('Level1')
            case 'Level2':
                return EntityFactory._create_level_entities('Level2')
            case _:
                return []

    @staticmethod
    def _create_backgrounds(level_name: str) -> list[Background]:
        config = LEVEL_CONFIG[level_name]
        return [
            Background(f"{config['bg_prefix']}{i}", config['bg_layers'] - 1)
            for i in range(config['bg_layers'])
        ]

    @staticmethod
    def _create_level_entities(level_name: str) -> dict:
        config = LEVEL_CONFIG[level_name]
        decorations = [
            DecorativeObject(
                f"{config['decor_prefix']}{config['decor_variants'][i]}",
                pos,
            )
            for i, pos in enumerate(config['decor_positions'])
        ]
        enemies = [
            Enemy(config['enemy_type'], world_x)
            for world_x in config['enemy_positions']
        ]
        player = Player(80)
        return {
            'backgrounds': EntityFactory._create_backgrounds(level_name),
            'decorations': decorations,
            'enemies': enemies,
            'player': player,
            'level_width': config['level_width'],
        }
