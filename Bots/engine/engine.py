import random
from abc import abstractmethod, ABC
from constants import GREEN, RED
from Bots.engine.evaluation import Evaluation
from board import Board
from pieces import Piece


class Engine(ABC):
    def __init__(self) -> None:
        pass

    @abstractmethod
    def move(self, board: Board) -> None:
        pass

    def _get_random_piece(self, pieces: Piece) -> any:
        return random.choice(pieces)

    def _get_random_move(self, valid_moves: list[tuple[int, int]]) -> any:
        return random.choice(valid_moves)

    def _random_move(self, board: Board) -> tuple[any, tuple[int, int]]:
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == GREEN]
        while True:
            if board.is_check(GREEN, board.board):
                pieces = [piece 
                            for piece in pieces
                                if board.get_valid_pos(piece, board.board)]

            piece = self._get_random_piece(pieces)
            board.cur_piece = piece

            valid_moves = board.get_valid_pos(piece, board.board)
            if not valid_moves:
                continue

            valid_move = self._get_random_move(valid_moves)
            if not valid_move:
                continue

            if board.move_piece(piece, *valid_move):
                board.execute_move(*valid_move)
                return piece, valid_move
            
    def _get_value_of_greedy_move(self, 
                                  board: Board, 
                                  row: int, 
                                  col: int) -> int:
        other_piece = board[row][col]
        if other_piece: return Evaluation.get_piece_value(other_piece)
        return 0
    
    def _greedy_move(self, board: Board) -> tuple[any, tuple[int, int]]:
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == GREEN]

        max_score = float("-inf")
        pos = None
        cur_piece = None
        for piece in pieces:
            valid_moves = board.get_valid_pos(piece, board.board)
            scores = [
                self._get_value_of_greedy_move(board.board, *move) 
                    for move in valid_moves
            ]
            for i, score in enumerate(scores):
                if score > max_score:
                    pos = valid_moves[i]
                    max_score = score
                    cur_piece = piece

        if max_score > 0:
            board.cur_piece = cur_piece
            board.execute_move(*pos)
            board.cur_piece = cur_piece
            return cur_piece, pos
        else:
            return self._random_move(board)
        
    def _get_value_of_the_state(self, board: Board) -> int:
        score = 0
        for row_ in board.board:
            for piece in row_:
                if piece is None:
                    continue

                if piece.color == GREEN:
                    score += Evaluation.get_piece_value(piece) + Evaluation.get_pos_value(piece)
                elif piece.color == RED:
                    score -= Evaluation.get_piece_value(piece) + Evaluation.get_pos_value(piece)

        return score

