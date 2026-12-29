from game_entity import GameEntity

class Player(GameEntity):
    def __init__(self, x: int, y: int):
        super().__init__("assets/images/player.png", x, y, 20)
