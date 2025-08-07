from copy import copy
from board import Board

def copy_board(board: Board) -> Board:
        new_board = copy(board)
        new_board.board = new_board._copy_board(board.board)
        new_board.cur_piece = new_board.board[board.cur_piece.row][board.cur_piece.col]

        return new_board