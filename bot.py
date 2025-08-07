class Bot(object):
    def __init__(self, bot_engine: object) -> None:
        self.engine = bot_engine

    def move(self, board: any) -> None:
        self.engine.move(board)