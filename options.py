import pygame as pg
from pygame.surface import Surface

from components import Button
from board import Board
from constants import GAME_BG_COLOR

class Options:
    BUTTON_SIZE: tuple[int, int] = (150, 40)
    BUTTON_SIZE_HOVER: tuple[int, int] = (250, 50)

    FONT_FILENAME: str = 'NotoSerifSC-Bold.ttf'
    FONT_SIZE: int = 20
    BUTTON_SPACE_BETWEEN: int = 30

    TRACEBACK_BUTTON_SIZE: tuple[int, int] = (100, 50)
    TRACEBACK_BUTTON_TOP_PADDING: int = 100

    BUTTON_LEFT_PADDING: int = 200
    BUTTON_BOTTON_PADDING: int = 50
    
    BORDER_RADIUS: int = 10

    def __init__(self, board: Board, game: any) -> None:
        self.board = board
        self.game = game

        RESET_BUTTON_POS = (
            self.board.board_img.get_width() + self.BUTTON_LEFT_PADDING, 
            self.board.board_img.get_height() // 2 - self.BUTTON_BOTTON_PADDING
        )
        self.reset_button = Button(
            RESET_BUTTON_POS,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            content="New Game",
            color=GAME_BG_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        RESIGN_BUTTON_POS = (
            self.board.board_img.get_width() + self.BUTTON_LEFT_PADDING, 
            self.board.board_img.get_height() // 2
        )
        self.resign_button = Button(
            RESIGN_BUTTON_POS,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            content="Resign",
            color=GAME_BG_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        REQUESTDRAW_BUTTON_POS = (
            self.board.board_img.get_width() + self.BUTTON_LEFT_PADDING, 
            self.board.board_img.get_height() // 2 + self.BUTTON_BOTTON_PADDING
        )
        self.request_draw_button = Button(
            REQUESTDRAW_BUTTON_POS,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            content="Request Draw",
            color=GAME_BG_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        TRACEBACK_BUTTON_POS = (
            self.board.board_img.get_width() + self.BUTTON_LEFT_PADDING, 
            self.TRACEBACK_BUTTON_TOP_PADDING
        )
        self.traceback_button = Button(
            TRACEBACK_BUTTON_POS,
            self.TRACEBACK_BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            content="Undo",
            color=GAME_BG_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        BACKTOLOBBY_BUTTON_POS = (
            self.board.board_img.get_width() + self.BUTTON_LEFT_PADDING, 
            self.board.board_img.get_height() // 2 + self.BUTTON_BOTTON_PADDING * 2 + self.BUTTON_SIZE[1]
        )
        self.backtolobby_button = Button(
            BACKTOLOBBY_BUTTON_POS,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            content="Back to Lobby",
            color=GAME_BG_COLOR,
            border_radius=self.BORDER_RADIUS
        )

    def render(self, surface: Surface) -> None:
        self.reset_button.render(surface)
        self.resign_button.render(surface)
        self.request_draw_button.render(surface)
        self.traceback_button.render(surface)
        self.backtolobby_button.render(surface)

    def handle_buttons(self, event: any) -> None:
        if event.type == pg.MOUSEMOTION:
            self.reset_button.handle_hover(event)
            self.resign_button.handle_hover(event)
            self.request_draw_button.handle_hover(event)
            self.traceback_button.handle_hover(event)
            self.backtolobby_button.handle_hover(event)

        if event.type == pg.MOUSEBUTTONDOWN:
            if self.reset_button.rect.collidepoint(event.pos):
                self.board.reset()
            elif self.resign_button.rect.collidepoint(event.pos):
                self.board.resign()
            elif self.request_draw_button.rect.collidepoint(event.pos):
                self.board.request_draw()
            elif self.traceback_button.rect.collidepoint(event.pos):
                self.board.trace_back_step()
            elif self.backtolobby_button.rect.collidepoint(event.pos):
                self.game.is_start_game = self.game.ZERO
                self.board.reset()