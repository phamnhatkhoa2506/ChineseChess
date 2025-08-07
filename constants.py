IMAGE_DIR: str = './assets/images/'
FONT_DIR: str = './assets/fonts/Noto_Serif_SC/Noto_Serif_SC/static/'
BOARD_ROWS: int = 10
BOARD_COLS: int = 9

GREEN_GENERAL_ROW_LIMIT: tuple[int, int] = (0, 2)
RED_GENERAL_ROW_LIMIT: tuple[int, int] = (7, 9)
GENERAL_COL_LIMIT: tuple[int, int] = (3, 5)
GREEN_PALACE_ROW_LIMIT: tuple[int, int] = (0, 4)
RED_PALACE_ROW_LIMIT: tuple[int, int] = (5, 9)

RED: int = -1
GREEN: int = 1

TOP_PADDING: int = 58
LEFT_PADDING: int = 58

VERTICAL_STEP: int = 67
HORIZONTAL_STEP: int = 66.75

RED_COLOR: tuple[int, int, int] = (255, 0, 0)
GREEN_COLOR: tuple[int, int, int] = (0, 255, 0)
YELLOW_COLOR: tuple[int, int, int] = (255, 255, 0)
WHITE_COLOR: tuple[int, int, int] = (255, 255, 255)
BLACK_COLOR: tuple[int, int, int] = (0, 0, 0)
GAME_BG_COLOR: tuple[int, int, int] = (255, 204, 153)

RED_TURN_COLOR: tuple[int, int, int] = (255, 0, 0)
GREEN_TURN_COLOR: tuple[int, int, int] = (0, 10, 0)

TURN_RECT_EDGE: tuple[int, int] = (20, 20)

TURN_RECT_LEFT_PADDING: int = 100
TURN_RECT_BOTTOM_PADDING: int = 20
EPS_PADDING: int = 1
COL_NEED_PADDING: set[int] = {1, 2, 5, 6}

PIECE_CIRCLE_RADIUS: int = 32
PIECE_CIRCLE_THICK: int = 5
MOVED_POSITION_CIRCLE_RADIUS: int = 8

from enum import Enum

class Side(Enum):
    UP: int = 0
    DOWN: int = 1  
    LEFT: int = 2
    RIGHT: int = 3