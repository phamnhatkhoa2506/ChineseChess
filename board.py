from copy import copy
from collections import deque

import pygame as pg
from pygame import Surface, transform, Rect
from pygame.font import Font

from pieces import Piece, General, Advisor, Chariot, Elephant, Horse, Cannon, Pawn
from constants import *

class Board:
    BOARD_SIZE: tuple[int, int] = (650, 720)
    BOARD_POS: tuple[int, int] = (0, 0)

    FONT_FILENAME: str = 'NotoSerifSC-Bold.ttf'
    FONT_SIZE: int = 30
    FONT_COLOR: tuple[int, int, int] = (200, 100, 100)

    def __init__(self) -> None:
        self.board: list[list[Piece | None]] = [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
        self.turn = RED
        self.turn_cnt = 0
        self.is_start = False
        self.cur_piece: Piece | None = None
        self.cur_rects: list[Rect] = []
        self.possible_pos: list[list[int, int]] = []
        self.board_img = transform.smoothscale(pg.image.load(IMAGE_DIR + 'board.png'), self.BOARD_SIZE)
        self.rect = self.board_img.get_rect(topleft=self.BOARD_POS)
        self.winner = ""
        self.font = Font(FONT_DIR + self.FONT_FILENAME, self.FONT_SIZE)
        self.text_surface =  self.font.render(self.winner, True, self.FONT_COLOR)
        self.text_rect = self.text_surface.get_rect(center=(self.board_img.get_width() // 2, self.board_img.get_height() // 2))
        self.board_buffer = deque()
        self.winner_buffer = deque()
        self.turn_buffer = deque()

        with open('init_situation.txt', 'r') as f:
            situation = f.readlines()
            situation = [line.strip().split() for line in situation]
            self._init_board(situation)

    def _place_piece(self, piece_info: list[str]) -> None:
        type_, color, row, col = piece_info[0], int(piece_info[1]), int(piece_info[2]), int(piece_info[3])
        match type_:
            case "charitot":
                img_file_name = 'xe_do.png' if color == RED else 'xe_xanh.png'
                self.board[row][col] = Chariot(color, img_file_name, col, row)
            case 'horse':
                img_file_name = 'ma_do.png' if color == RED else 'ma_xanh.png'
                self.board[row][col] = Horse(color, img_file_name, col, row)
            case 'elephant':
                img_file_name = 'voi_do.png' if color == RED else 'voi_xanh.png'
                self.board[row][col] = Elephant(color, img_file_name, col, row)
            case 'advisor':
                img_file_name = 'si_do.png' if color == RED else 'si_xanh.png'
                self.board[row][col] = Advisor(color, img_file_name, col, row)
            case 'general':
                img_file_name = 'tuong_do.png' if color == RED else 'tuong_xanh.png'
                self.board[row][col] = General(color, img_file_name, col, row)
            case 'cannon':
                img_file_name = 'phao_do.png' if color == RED else 'phao_xanh.png'
                self.board[row][col] = Cannon(color, img_file_name, col, row)
            case 'pawn':
                img_file_name = 'tot_do.png' if color == RED else 'tot_xanh.png'
                self.board[row][col] = Pawn(color, img_file_name, col, row)
                
    def _init_board(self, situation: list[list[str]]) -> None: [self._place_piece(piece_info) for piece_info in situation]

    def _switch_turn(self) -> None: self.turn = RED if self.turn == GREEN else GREEN

    def _copy_board(self, board) -> list[list[Piece | None]]: return [[copy(piece) if piece is not None else None for piece in row] for row in board]

    @staticmethod
    def _get_opposite_color(color: int) -> int:
        return GREEN if color == RED else RED

    def move_piece(self, piece: Piece, new_row: int, new_col: int) -> bool:
        if new_row < 0 or new_row >= BOARD_ROWS or new_col < 0 or new_col >= BOARD_COLS: return False
        if self._is_suiside_move(piece, new_row, new_col, self.board): return False
        if not self.board[piece.row][piece.col]: return False
        if not piece.validate_move(new_row, new_col, self.board): return False

        return True
    
    def execute_move(self, new_row: int, new_col: int):
        self.winner_buffer.append(self.winner)
        self.board_buffer.appendleft(self._copy_board(self.board))
        self.turn_buffer.append(self.turn)
        
        cur_row, cur_col = self.cur_piece.row, self.cur_piece.col
        self.board[cur_row][cur_col] = None
        self.board[new_row][new_col] = self.cur_piece

        self._switch_turn()

        self.cur_piece.move(new_row, new_col)
        self.cur_piece = None

        check_red = self.is_check(RED, self.board)
        check_black = self.is_check(GREEN, self.board)
        if check_red or check_black:
            self.winner = "Red Checked!" if check_red else "Green Checked!"
            if self.is_checkmate(self.turn, self.board):
                self.winner = "Green Win!" if self.turn == RED else "Red Win!"
                self.is_start = False
        else:
            if self._is_stalemate(self.turn, self.board):
                self.winner = "Green Win!" if self.turn == RED else "Red Win!"
                self.is_start = False
            elif self._is_draw(self.board):
                self.winner = "Draw"
                self.is_start = False
            else:
                self.winner = ""
            
    def _find_enemies(self, color: int, board: list[list[Piece | None]]) -> list[Piece]: return [ piece for row in board for piece in row if piece and piece.color == color ]
    
    def _find_general(self, color: int, board: list[list[Piece | None]]) -> tuple[int, int] | None:
        for row in board:
            for piece in row:
                if piece and piece.piece_type == 'general' and piece.color != color: return (piece.row, piece.col)

        return None

    def is_check(self, color: int, board: list[list[Piece | None]]) -> bool:
        general_pos = self._find_general(color, board)
        if not general_pos: return False
        
        enemies = self._find_enemies(color, board)
        for enemy in enemies: 
            if enemy.validate_move(*general_pos, board): return True
        return False

    def _is_suiside_move(self, piece: Piece, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        board_copy = self._copy_board(board)
        piece_copy = copy(piece)
        piece_copy.move(new_row, new_col)
        board_copy[piece.row][piece.col] = None
        board_copy[new_row][new_col] = piece_copy
        color = self._get_opposite_color(piece.color)
        return self.is_check(color, board_copy)
    
    def is_checkmate(self, color: int, board: list[list[Piece | None]]) -> bool:
        enemies = self._find_enemies(color, board)
        for enemy in enemies:
            for pos in self._get_possible_pos(enemy):
                new_row, new_col = pos
                if new_row < 0 or new_row >= BOARD_ROWS or new_col < 0 or new_col >= BOARD_COLS: continue
                if not enemy.validate_move(new_row, new_col, board): continue
                if not self._is_suiside_move(enemy, new_row, new_col, board): return False

        return True

    def _is_stalemate(self, color: int, board: list[list[Piece | None]]) -> bool:
        for row in board:
            for piece in row:
                if piece and piece.color == color:
                    possible_pos = self.get_valid_pos(piece, self.board)
                    if possible_pos: return False

        return True
    
    def _is_draw(self, board: list[list[Piece | None]]) -> bool:
        for row in board:
            for piece in row:
                if piece and \
                   piece.piece_type != "advisor" and \
                   piece.piece_type != "general" and \
                   piece.piece_type != "elephant":
                    return False
                
        if len(self.board_buffer) < 10:
            return True
        else:
            pass

        return True

    def _get_possible_pos(self, piece: Piece) -> list[tuple[int, int]]:
        row, col, dir_, type_ = piece.row, piece.col, piece.dir, piece.piece_type
        pos = []

        if type_ in {'cannon', 'chariot', 'horse'}:
            for i in range(len(dir_)):
                for j in range(len(dir_[i])):
                    row_change, col_change = dir_[i][j]
                    if row_change == 0 and col_change == 0: continue
                    pos.append([row + row_change, col + col_change])
        else:
            for i in range(len(dir_)):
                row_change, col_change = dir_[i]
                if row_change == 0 and col_change == 0: continue
                pos.append([row + row_change, col + col_change])

        return pos
    
    def get_valid_pos(self, piece: Piece, board: list[list[Piece | None]]) -> list[tuple[int, int]]:
        possible_pos = self._get_possible_pos(piece)
        valid_pos = []
        for p in possible_pos:
            r, c = p
            if r < 0 or r >= BOARD_ROWS or c < 0 or c >= BOARD_COLS: continue
            if piece.validate_move(r, c, board) and not self._is_suiside_move(piece, r, c, self.board): valid_pos.append(p)

        return valid_pos

    def render(self, surface: Surface) -> None:
        surface.blit(self.board_img, self.rect) 
        self._render_turn(surface) 
        self._render_pieces(surface) 
        self._render_possible_moves(surface)
        self._render_text(surface)

    def _render_text(self, surface: Surface) -> None:
        self.text_surface =  self.font.render(self.winner, True, self.FONT_COLOR)
        self.text_rect = self.text_surface.get_rect(center=(self.board_img.get_width() // 2, self.board_img.get_height() // 2))
        surface.blit(self.text_surface, self.text_rect)

    def _render_pieces(self, surface: Surface) -> None:
        for row in self.board:
            for piece in row:
                if piece is not None: piece.render(surface)

    def _render_turn(self, surface: Surface) -> None:
        if self.turn == GREEN: pg.draw.rect(surface, GREEN_TURN_COLOR, (LEFT_PADDING + HORIZONTAL_STEP * (BOARD_COLS - 1) + TURN_RECT_LEFT_PADDING, TOP_PADDING, *TURN_RECT_EDGE))
        else: pg.draw.rect(surface, RED_TURN_COLOR, (LEFT_PADDING + HORIZONTAL_STEP * (BOARD_COLS - 1) + TURN_RECT_LEFT_PADDING, TOP_PADDING + VERTICAL_STEP * (BOARD_ROWS - 1) - TURN_RECT_BOTTOM_PADDING, *TURN_RECT_EDGE))

    def _render_possible_moves(self, surface: Surface) -> None:
        if self.cur_piece is not None:
            self.cur_rects = []

            color = RED_COLOR if self.cur_piece.color == RED else GREEN_COLOR
            pos   = (LEFT_PADDING + HORIZONTAL_STEP * self.cur_piece.col + EPS_PADDING, TOP_PADDING + self.cur_piece.row * VERTICAL_STEP) \
                    if self.cur_piece.col in COL_NEED_PADDING \
                    else (LEFT_PADDING + HORIZONTAL_STEP * self.cur_piece.col, TOP_PADDING + self.cur_piece.row * VERTICAL_STEP)
            
            pg.draw.circle(surface, color, pos, PIECE_CIRCLE_RADIUS, PIECE_CIRCLE_THICK)

            for pos in self.possible_pos:
                row, col = pos
                if row < 0 or row >= BOARD_ROWS or col < 0 or col >= BOARD_COLS: continue
                if self.board[row][col] is not None:
                    self.cur_rects.append(pg.draw.circle(surface, YELLOW_COLOR, (col * HORIZONTAL_STEP + LEFT_PADDING, row * VERTICAL_STEP + TOP_PADDING), MOVED_POSITION_CIRCLE_RADIUS))
                    continue
                self.cur_rects.append(pg.draw.circle(surface, color, (col * HORIZONTAL_STEP + LEFT_PADDING, row * VERTICAL_STEP + TOP_PADDING), MOVED_POSITION_CIRCLE_RADIUS))

    def handle_click(self, pos: tuple[int, int]) -> None:
        if not self.is_start: return 
        
        for r in self.board:
            for piece in r:
                if piece is None: continue

                if self.cur_piece is None:
                    if piece.color == self.turn and piece.rect.collidepoint(pos):
                        self.cur_piece = piece
                        self.possible_pos = self.get_valid_pos(piece, self.board)
                        return
                else:
                    for i, rect in enumerate(self.cur_rects):
                        if rect.collidepoint(pos):
                            new_row, new_col = self.possible_pos[i]
                            res = self.move_piece(self.cur_piece, new_row, new_col)
                            if res: self.execute_move(new_row, new_col)
                            return
                
                    if piece.color == self.turn and piece.rect.collidepoint(pos):
                        self.cur_piece = piece
                        self.possible_pos = self.get_valid_pos(piece, self.board)
                        return

        # Considering !!!   
        self.cur_piece = None   
        self.cur_rects = []
        self.possible_pos = []

    def reset(self) -> None:
        self.board: list[list[Piece | None]] = [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
        self.turn = RED
        self.turn_cnt = 0
        self.is_start = True
        self.cur_piece: Piece | None = None
        self.cur_rects: list[Rect] = []
        self.possible_pos: list[list[int, int]] = []
        self.board_img = transform.smoothscale(pg.image.load(IMAGE_DIR + 'board.png'), (650, 720))
        self.rect = self.board_img.get_rect(topleft=(0, 0))
        self.winner = ""
        self.winner_buffer = deque()
        self.board_buffer = deque()

        with open('init_situation.txt', 'r') as f:
            situation = f.readlines()
            situation = [line.strip().split() for line in situation]
            self._init_board(situation)

    def resign(self) -> None:
        if self.is_start:
            self.winner = "Red Win!" if self.turn == RED else "Green Win!"
            self.is_start = False

    def request_draw(self) -> None:
        if self.is_start:
            self.winner = "Draw"
            self.is_start = False

    def trace_back_step(self) -> None:
        if self.is_start:
            self.board = self.board_buffer.popleft() if len(self.board_buffer) > 0 else self.board
            self.winner = self.winner_buffer.popleft() if len(self.winner_buffer) > 0 else self.winner
            self.turn = self.turn_buffer.popleft() if len(self.turn_buffer) > 0 else self.turn
            self.cur_piece = None   
            self.cur_rects = []
            self.possible_pos = []
            

        
