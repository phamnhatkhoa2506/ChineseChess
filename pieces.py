from abc import ABC, abstractmethod

import pygame as pg
from pygame import Surface, transform
from constants import *

class Piece:
    ...


class Piece(ABC):
    IMAGE_DIR: str = './assets/images/'

    def __init__(self, 
                 color: int, 
                 piece_type: str, 
                 img_path: str,
                 col: int,
                 row: int) -> None:
        self.color = color
        self.piece_type = piece_type
        self.image = pg.image.load(IMAGE_DIR + img_path) if color == RED else transform.rotate(pg.image.load(IMAGE_DIR + img_path), 180)
        self.col = col
        self.row = row
        self.rect = self.image.get_rect(topleft=self.pos)

    @property
    def pos(self): return (LEFT_PADDING + HORIZONTAL_STEP * self.col - self.image.get_width() // 2, TOP_PADDING + self.row * VERTICAL_STEP - self.image.get_height() // 2)

    def is_friendly(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        unknown = board[new_row][new_col]
        return unknown and unknown.color == self.color
    
    def check_move(self, new_row: int, new_col: int, valid: list[tuple[int, int]], board: list[list[Piece | None]]) -> bool:
        if self.is_friendly(new_row, new_col, board): return False
        row_change, col_change = new_row - self.row, new_col - self.col
        return any([row_change == i[0] and col_change == i[1] for i in valid])

    def move(self, new_row: int, new_col: int) -> None: self.row, self.col = new_row, new_col

    @abstractmethod
    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        pass

    def render(self, surface: Surface) -> None:
        self.rect = self.image.get_rect(topleft=self.pos)
        surface.blit(self.image, self.rect)

    def __repr__(self) -> str: return f'{'Red' if self.color == RED else 'Green'} {self.piece_type}'


class General(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'general', img_path, col, row)
        self.dir = [[1, 0], [-1, 0], [0, 1], [0, -1], [0, 0]]; # dir[4] is the attack movement

    def find_col_tgt(self, color: int, board: list[list[Piece | None]]) -> list[int, int] | None:
        if color == GREEN:
            for i in range(self.row + 1, BOARD_ROWS):
                if not board[i][self.col]: continue
                if board[i][self.col].piece_type != 'general': break

                return [i - self.row, 0]
        else:
            for i in range(self.row - 1, -1, -1):
                if not board[i][self.col]: continue
                if board[i][self.col].piece_type != 'general': break

                return [i - self.row, 0]

        return None
    
    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []

        if self.col != 3: valid.append(self.dir[3])
        if self.col != 5: valid.append(self.dir[2])

        if self.color == GREEN:
            if self.row != 0: valid.append(self.dir[1])
            if self.row != 2: valid.append(self.dir[0])

            tgt = self.find_col_tgt(GREEN, board)
        else:
            if self.row != 9: valid.append(self.dir[0])
            if self.row != 7: valid.append(self.dir[1])

            tgt = self.find_col_tgt(RED, board)

        if tgt:
            valid.append(tgt)
            self.dir[4] = tgt
        else:
            self.dir[4] = [0, 0]

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "帅" if self.color == RED else "将"

    def __str__(self) -> str: return "K" if self.color == RED else 'k'


class Chariot(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'chariot', img_path, col, row)
        self.dir = [
            [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0]],
            [[-1, 0], [-2, 0], [-3, 0], [-4, 0], [-5, 0], [-6, 0], [-7, 0], [-8, 0], [-9, 0]],
            [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8]],
            [[0, -1], [0, -2], [0,-3],[0, -4],[0, -5],[0, -6],[0, -7],[0, -8]]   
        ]

    def row_limit(self, side: Side, board: list[list[Piece | None]]) -> int:
        dir_row = 1 if side == Side.UP else 0
        limit = -1

        for i in range(BOARD_ROWS - 1):
            new_row = self.row + self.dir[dir_row][i][0]
            if new_row < 0 or new_row >= BOARD_ROWS: break

            limit += 1
            if new_row >= 0 and new_row < BOARD_ROWS and board[new_row][self.col]: break

        return limit
    
    def col_limit(self, side: Side, board: list[list[Piece | None]]) -> int:
        dir_col = 2 if side == Side.RIGHT else 3
        limit = -1

        for i in range(BOARD_COLS - 1):
            new_col = self.col + self.dir[dir_col][i][1]
            if new_col < 0 or new_col >= BOARD_COLS: break

            limit += 1
            if new_col >= 0 and new_col < BOARD_COLS and board[self.row][new_col]: break

        return limit
    
    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []

        up = self.row_limit(Side.UP, board)
        valid.extend(self.dir[1][i] for i in range(up + 1))

        down = self.row_limit(Side.DOWN, board)
        valid.extend(self.dir[0][i] for i in range(down + 1))

        right = self.col_limit(Side.RIGHT, board)
        valid.extend(self.dir[2][i] for i in range(right + 1))

        left = self.col_limit(Side.LEFT, board) 
        valid.extend(self.dir[3][i] for i in range(left + 1))

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "车" if self.color == RED else "車"

    def __str__(self) -> str: return "R" if self.color == RED else 'r'


class Cannon(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'cannon', img_path, col, row)
        self.dir = [
            [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0]], # down
            [[-1, 0], [-2, 0], [-3, 0], [-4, 0], [-5, 0], [-6, 0], [-7, 0], [-8, 0], [-9, 0]], # up
            [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8]], # right
            [[0, -1], [0, -2], [0, -3], [0, -4], [0, -5], [0, -6], [0, -7], [0, -8]], # left
            [[0, 0], [0, 0], [0, 0], [0, 0]]  # attack
        ]

    def row_limit(self, side: Side, board: list[list[Piece | None]]) -> int:
        dir_row = 1 if side == Side.UP else 0
        limit = -1

        for i in range(BOARD_ROWS - 1):
            new_row = self.row + self.dir[dir_row][i][0]
            if new_row < 0 or new_row >= BOARD_ROWS: break

            limit += 1
            if new_row >= 0 and new_row < BOARD_ROWS and board[new_row][self.col]: break

        return limit
    
    def col_limit(self, side: Side, board: list[list[Piece | None]]) -> int:
        dir_col = 2 if side == Side.RIGHT else 3
        limit = -1

        for i in range(BOARD_COLS - 1):
            new_col = self.col + self.dir[dir_col][i][1]
            if new_col < 0 or new_col >= BOARD_COLS: break

            limit += 1
            if new_col >= 0 and new_col < BOARD_COLS and board[self.row][new_col]: break

        return limit
    
    def find_row_tgt(self, side: Side, board: list[list[Piece | None]], row_limit: int) -> int | None:
        dir_row = 1 if side == Side.UP else 0
    
        for i in range(row_limit + 1, BOARD_ROWS - 1):
            new_row = self.row + self.dir[dir_row][i][0]
            if new_row >= 0 and new_row < BOARD_ROWS and board[new_row][self.col]: 
                return self.dir[dir_row][i]

        return None

    def find_col_tgt(self, side: Side, board: list[list[Piece | None]], col_limit: int) -> int | None:
        dir_col = 2 if side == Side.RIGHT else 3

        for i in range(col_limit + 1, BOARD_COLS - 1):
            new_col = self.col + self.dir[dir_col][i][1]
            if new_col >= 0 and new_col < BOARD_COLS and board[self.row][new_col]:
                return self.dir[dir_col][i]
            
        return None

    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []

        up = self.row_limit(Side.UP, board)
        up_block = up - 1 if board[new_row][new_col] else up
        valid.extend(self.dir[1][i] for i in range(up_block + 1))
        up_tgt = self.find_row_tgt(Side.UP, board, up)
        if up_tgt:
            valid.append(up_tgt)
            self.dir[4][0] = up_tgt
        else:
            self.dir[4][0] = [0, 0]

        down = self.row_limit(Side.DOWN, board)
        down_block = down - 1 if board[new_row][new_col] else down
        valid.extend(self.dir[0][i] for i in range(down_block + 1))
        down_tgt = self.find_row_tgt(Side.DOWN, board, down)
        if down_tgt:
            valid.append(down_tgt)
            self.dir[4][1] = down_tgt
        else:
            self.dir[4][1] = [0, 0]

        right = self.col_limit(Side.RIGHT, board)
        right_block = right - 1 if board[new_row][new_col] else right
        valid.extend(self.dir[2][i] for i in range(right_block + 1))
        right_tgt = self.find_col_tgt(Side.RIGHT, board, right)
        if right_tgt:
            valid.append(right_tgt)
            self.dir[4][2] = right_tgt
        else:
            self.dir[4][2] = [0, 0]

        left = self.col_limit(Side.LEFT, board) 
        left_block = left - 1 if board[new_row][new_col] else left
        valid.extend(self.dir[3][i] for i in range(left_block + 1))
        left_tgt = self.find_col_tgt(Side.LEFT, board, left)
        if left_tgt:   
            valid.append(left_tgt)
            self.dir[4][3] = left_tgt   
        else:   
            self.dir[4][3] = [0, 0]

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "炮" if self.color == RED else "砲"

    def __str__(self) -> str: return "C" if self.color == RED else 'c'


class Advisor(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'advisor', img_path, col, row)
        self.dir = [[1, 1], [1, -1], [-1, 1], [-1, -1]]

    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []

        if self.color == GREEN:
            if   self.row == 0 and self.col == 3: valid.append(self.dir[0])
            elif self.row == 0 and self.col == 5: valid.append(self.dir[1])
            elif self.row == 2 and self.col == 3: valid.append(self.dir[2])
            elif self.row == 2 and self.col == 5: valid.append(self.dir[3])
            else: valid.extend([[1, 1], [1, -1], [-1, 1], [-1, -1]])
        else:
            if   self.row == 7 and self.col == 3: valid.append(self.dir[0])
            elif self.row == 7 and self.col == 5: valid.append(self.dir[1])
            elif self.row == 9 and self.col == 3: valid.append(self.dir[2])
            elif self.row == 9 and self.col == 5: valid.append(self.dir[3])
            else: valid.extend([[1, 1], [1, -1], [-1, 1], [-1, -1]])

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "仕" if self.color == RED else "士"

    def __str__(self) -> str: return "A" if self.color == RED else 'a'


class Elephant(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'elephant', img_path, col, row)
        self.dir = [[-2, -2], [2, 2], [2, -2], [-2, 2]]

    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []
        cur_row, cur_col = self.row, self.col

        if cur_row - 1 >= 0 and cur_col - 1 >= 0 and board[cur_row - 1][cur_col - 1] is None: valid.append(self.dir[0])
        if cur_row + 1 < BOARD_ROWS and cur_col + 1 < BOARD_COLS and board[cur_row + 1][cur_col + 1] is None: valid.append(self.dir[1])
        if cur_row + 1 < BOARD_ROWS and cur_col - 1 >= 0 and board[cur_row + 1][cur_col - 1] is None: valid.append(self.dir[2])
        if cur_row - 1 >= 0 and cur_col + 1 < BOARD_COLS and board[cur_row - 1][cur_col + 1] is None: valid.append(self.dir[3])

        if self.color == RED and new_row < 4: return False
        if self.color == GREEN and new_row > 5: return False

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "相" if self.color == RED else "象"

    def __str__(self) -> str: return "B" if self.color == RED else 'b'


class Horse(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'horse', img_path, col, row)
        self.dir = [
            [[ 2,  1], [ 2, -1]],
            [[-1,  2], [ 1,  2]],
            [[-2,  1], [-2, -1]],
            [[ 1, -2], [-1, -2]],
        ]

    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = []
        cur_row, cur_col = self.row, self.col

        if cur_row + 1 < BOARD_ROWS and board[cur_row + 1][cur_col] is None: valid.extend(self.dir[0])
        if cur_col + 1 < BOARD_COLS and board[cur_row][cur_col + 1] is None: valid.extend(self.dir[1])
        if cur_row - 1 >= 0 and board[cur_row - 1][cur_col] is None: valid.extend(self.dir[2])
        if cur_col - 1 >= 0 and board[cur_row][cur_col - 1] is None: valid.extend(self.dir[3])

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "马" if self.color == RED else "馬"

    def __str__(self) -> str: return "N" if self.color == RED else 'n'


class Pawn(Piece):
    def __init__(self, color: int, img_path: str, col: int, row: int) -> None:
        super().__init__(color, 'pawn', img_path, col, row)
        self.dir = [[1, 0], [0, 0], [0, 0]] if color == GREEN else [[-1, 0], [0, 0], [0, 0]]
      
    def validate_move(self, new_row: int, new_col: int, board: list[list[Piece | None]]) -> bool:
        valid = [self.dir[0]]

        if self.color == GREEN and self.row >= 5:   
            self.dir[1:3] = [[0, -1], [0, 1]]
            valid.extend(self.dir[1:3])
        if self.color == RED   and self.row <= 4:   
            self.dir[1:3] = [[0, -1], [0, 1]]
            valid.extend(self.dir[1:3])

        return self.check_move(new_row, new_col, valid, board)

    def __repr__(self) -> str: return "兵" if self.color == RED else "卒"

    def __str__(self) -> str: return "P" if self.color == RED else 'p'