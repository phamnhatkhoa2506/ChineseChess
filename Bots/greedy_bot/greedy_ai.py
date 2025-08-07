from Bots.engine.engine import Engine


class GreedyEngine(Engine):
    def __init__(self) -> None:
        super(GreedyEngine, self).__init__()

    def move(self, board: any) -> None:
        self._greedy_move(board)










