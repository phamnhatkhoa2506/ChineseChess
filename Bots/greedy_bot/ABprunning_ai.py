from Bots.engine.engine import Engine
from board import Board
from Bots.engine.evaluation import Evaluation
from constants import GREEN
from commons import copy_board


class ABPrunningEngine(Engine):
    def __init__(self, max_depth: int = 3) -> None:
        super().__init__()

        self.max_depth = max_depth
        self.alpha = float("-inf")
        self.beta = float("inf")

        self.count = 0

    def _evaluate_move(self, board: Board, move: tuple[int, int]):
        new_board = copy_board(board)
        new_board.execute_move(*move)
        return self._get_value_of_the_state(new_board)

             
    def _abprunning_move(self, board: Board, depth: int, alpha: int, beta: int, is_maximizing: bool = True) -> int:
        if depth == 0: 
            return self._get_value_of_the_state(board)
        print(self.count)
        self.count += 1
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == board.turn]
        scores = []
        for piece in sorted(pieces, key=lambda p: Evaluation.get_piece_value(p), reverse=True):
            board.cur_piece = piece
            valid_moves = sorted(board.get_valid_pos(piece, board.board), key=lambda m: self._evaluate_move(board, m), reverse=True)
            for move in valid_moves:
                new_board = copy_board(board)
                new_board.execute_move(*move)
                if is_maximizing:
                    score = self._abprunning_move(new_board, depth - 1, alpha, beta, False)
                    scores.append(score)
                    alpha = max(alpha, score)
                    if beta <= alpha: return score
                else:
                    score = self._abprunning_move(new_board, depth - 1, alpha, beta, True)
                    scores.append(score)
                    beta = min(beta, score)
                    if beta <= alpha: return score

        return max(scores) if is_maximizing else min(scores)

    def _best_move(self, board: Board, alpha: int, beta: int) -> None:
        pieces = [piece 
                    for row in board.board
                        for piece in row
                            if piece and piece.color == GREEN]
        
        print(self.count)
        self.count += 1

        move_infos = []
        for piece in sorted(pieces, key=lambda p: Evaluation.get_piece_value(p), reverse=True):
            board.cur_piece = piece
            valid_moves = sorted(board.get_valid_pos(piece, board.board), key=lambda m: self._evaluate_move(board, m), reverse=True)
            for move in valid_moves:
                new_board = copy_board(board)
                new_board.execute_move(*move)
                score = self._abprunning_move(new_board, self.max_depth - 1, alpha, beta, False)
                move_infos.append([score, piece, move])
                alpha = max(alpha, score)
                if beta <= alpha:   
                    board.cur_piece = piece
                    board.execute_move(*move)
                    return

        score_list = [move_info[0] for move_info in move_infos]
        _, cur_piece, best_move = move_infos[score_list.index(min(score_list))]

        board.cur_piece = cur_piece
        board.execute_move(*best_move)
    
    def move(self, board: Board) -> None:
        self.board = board
        self._best_move(board, self.alpha, self.beta)

    