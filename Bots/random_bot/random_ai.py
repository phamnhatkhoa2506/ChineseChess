
from Bots.engine.engine import Engine

class RandomEngine(Engine):
    def __init__(self) -> None:
        super(RandomEngine, self).__init__()

    def move(self, board: any) -> None:
        self._random_move(board)