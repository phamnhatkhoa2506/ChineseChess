import math

from board import Board
from commons import copy_board
from pieces import Piece

class MCTSState:
    ...

class MCTSState:
    EXP_RATE = 12000

    def __init__(self, board: Board, move: tuple[int, int], piece: Piece) -> None:
        self.sum_score = 0
        self.visits = 0
        self.parent: MCTSState = None
        self.children: list[MCTSState] = []
        self.parent_move = move
        self.parent_piece = piece
        self.board = board
    
    def get_avg_score(self) -> float:
        return self.sum_score / self.visits
    
    @property
    def ucb_value(self) -> float:
        n = self.parent.visits
        visits = self.visits
        ave = self.get_avg_score()

        return ave + math.sqrt(self.EXP_RATE * math.log(n) / visits)
    
    @property
    def depth(self) -> int:
        r = 0
        temp = self.parent
        while temp:
            temp = temp.parent
            r += 1
    
        return r
    
    def set_parent(self, x: MCTSState) -> None:
        self.parent = x

    def generate_children(self) -> None:
        pieces = [piece 
                    for row in self.board.board 
                        for piece in row 
                            if piece and piece.color == self.board.turn]
        for piece in pieces:
            self.board.cur_piece = piece
            valid_moves = self.board.get_valid_pos(piece, self.board.board)
            for move in valid_moves:
                new_board = copy_board(self.board)
                new_board.execute_move(*move)
                new_board.cur_piece = new_board.board[self.board.cur_piece.row][self.board.cur_piece.col]
                child = MCTSState(new_board, move)
                child.set_parent(self)
                self.children.append(child)