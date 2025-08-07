from copy import copy

from Bots.engine.engine import Engine
from Bots.engine.evaluation import Evaluation
from constants import RED, GREEN
from board import Board

class MinimaxEngine(Engine):
    def __init__(self, max_depth: int = 3) -> None:
        super().__init__()

        self.max_depth = max_depth

    def _copy_board(self, board: Board):
        new_board = copy(board)
        new_board.board = new_board._copy_board(board.board)
        new_board.cur_piece = new_board.board[board.cur_piece.row][board.cur_piece.col]

        return new_board

    def _evaluate(self, board: Board) -> int:
        if board.is_checkmate(RED, board.board):
            return -10**10
        if board.is_checkmate(GREEN, board.board):
            return 10**10
        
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
             
    def _minimax_move(self, board: Board, depth: int, is_maximizing: bool = True) -> int:
        if depth == 0: 
            return self._evaluate(board)
        
        turn = GREEN if is_maximizing else RED
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == turn]
        best_score = float("-inf") if is_maximizing else float("inf")
        for piece in pieces:
            valid_moves = board.get_valid_pos(piece, board.board)
            board.cur_piece = piece
            for move in valid_moves:
                new_board = self._copy_board(board)
                new_board.execute_move(*move)
                if is_maximizing:
                    score = self._minimax_move(new_board, depth - 1, False); print(score)
                    best_score = max(score, best_score)
                else:
                    score = self._minimax_move(new_board, depth - 1, True); print(score)
                    best_score = min(score, best_score)
        return best_score

    def _best_move(self, board: Board) -> None:
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == GREEN]
        best_score = float("-inf")
        cur_piece = None
        best_move = None
        for piece in pieces:
            valid_moves = board.get_valid_pos(piece, board.board)
            board.cur_piece = piece
            for move in valid_moves:
                new_board = self._copy_board(board)
                new_board.execute_move(*move)
                score = self._minimax_move(new_board, self.max_depth - 1, False); print(score)
                if score > best_score:
                    best_score = score
                    cur_piece = piece
                    best_move = move

        self.board.cur_piece = cur_piece
        self.board.execute_move(*best_move)
    
    def move(self, board: Board) -> None:
        self.board = board
        self._best_move(board)