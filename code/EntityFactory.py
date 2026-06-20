from code.Enemy import Enemy
from code.Player import Player


class EntityFactory:
    @staticmethod
    def create_player(x=80, y=350):
        return Player(x, y)

    @staticmethod
    def create_enemy(x=500, y=390):
        return Enemy(x, y)
