import pygame as pg
from pygame.surface import Surface

from components import Button
from constants import IMAGE_DIR, WHITE_COLOR

class Lobby:
    BACKGROUND_FILENAME: str = './header.jpg'
    HEADER_BOTTOM_PADDING: int  = 200
    FONT_FILENAME: str = 'NotoSerifSC-Bold.ttf'
    FONT_SIZE: int = 30
    FONT_SIZE_HOVER: int = 40

    BUTTON_SIZE: tuple[int, int] = (300, 50)
    BUTTON_SIZE_HOVER: tuple[int, int] = (350, 60)

    BUTTON_SPACE_BETWEEN: int = 50

    HOVER_COLOR: tuple[int, int, int] = (255, 230, 255)

    BORDER_RADIUS: int = 20

    def __init__(self, game: any) -> None:
        self.game = game
        self.background = pg.image.load(IMAGE_DIR + self.BACKGROUND_FILENAME)

        start_1vs1_off_button_pos = (int(self.game.screen_width // 2), int(self.game.screen_height // 2))
        self.start_1vs1_off_button = Button(
            start_1vs1_off_button_pos,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            font_size_hover=self.FONT_SIZE_HOVER,
            content='Play 1 vs 1 Offline',
            hover_color=self.HOVER_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        start_1vs1_on_button_pos = (int(self.game.screen_width // 2), int(self.game.screen_height // 2) + self.BUTTON_SIZE[1] + self.BUTTON_SPACE_BETWEEN)
        self.start_1vs1_on_button = Button(
            start_1vs1_on_button_pos,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            font_size_hover=self.FONT_SIZE_HOVER,
            content='Play 1 vs 1 Online',
            hover_color=self.HOVER_COLOR,
            border_radius=self.BORDER_RADIUS
        )

        start_1vsAI_button_pos = (int(self.game.screen_width // 2), int(self.game.screen_height // 2) + self.BUTTON_SIZE[1] * 2 + self.BUTTON_SPACE_BETWEEN * 2)
        self.start_1vsAI_button = Button(
            start_1vsAI_button_pos,
            self.BUTTON_SIZE,
            self.BUTTON_SIZE_HOVER,
            font_filename=self.FONT_FILENAME,
            font_size=self.FONT_SIZE,
            font_size_hover=self.FONT_SIZE_HOVER,
            content='Play Man vs AI',
            hover_color=self.HOVER_COLOR,
            border_radius=self.BORDER_RADIUS
        )

    def render(self, surface: Surface) -> None:
        surface.fill(WHITE_COLOR)
        surface.blit(self.background, (int(self.game.screen_width // 2 - self.background.get_width() // 2), int(self.game.screen_height // 2 - self.background.get_height() // 2 - self.HEADER_BOTTOM_PADDING)))
        self.start_1vs1_off_button.render(surface)
        self.start_1vs1_on_button.render(surface)
        self.start_1vsAI_button.render(surface)

    def handle_buttons(self, event: any):
        if event.type == pg.MOUSEMOTION:
            self.start_1vs1_off_button.handle_hover(event)
            self.start_1vs1_on_button.handle_hover(event)
            self.start_1vsAI_button.handle_hover(event)
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.start_1vs1_off_button.rect.collidepoint(event.pos):
                if not self.game.is_start_game:
                    self.game.is_start_game = self.game.ONE
                    self.game.board.is_start = True
            elif self.start_1vs1_on_button.rect.collidepoint(event.pos):
                if not self.game.is_start_game:
                    self.game.is_start_game = self.game.TWO
                    self.game.board.is_start = True
            elif self.start_1vsAI_button.rect.collidepoint(event.pos):
                if not self.game.is_start_game:
                    self.game.is_start_game = self.game.THREE
                    self.game.board.is_start = True
            