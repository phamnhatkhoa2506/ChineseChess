import pygame as pg
from pygame.surface import Surface
from pygame.font import Font
from pygame import Rect

from constants import WHITE_COLOR, BLACK_COLOR, FONT_DIR

class Button:
    def __init__(self, 
                 pos: tuple[int, int], 
                 size: tuple[int, int], 
                 size_hover: tuple[int, int],
                 font_filename: str, 
                 font_size: int = 20, 
                 font_size_hover: int = 30,
                 content: str = "", 
                 text_color: tuple = BLACK_COLOR,
                 color: tuple = WHITE_COLOR, 
                 hover_color: tuple = WHITE_COLOR,
                 border_radius: int = 0,
                 **kwargs) -> None:
        self.pos = pos
        self.rect_pos = (pos[0] - size[0] // 2, pos[1] - size[1] // 2)
        self.font_filename = font_filename
        self.font_size = font_size
        self.font_size_hover = font_size_hover
        self.cur_font_size = self.font_size
        self.font = Font(FONT_DIR + font_filename, font_size)
        self.content = content
        self.color = color
        self.hover_color = hover_color
        self.cur_color = self.color
        self.text_color = text_color
        self.size = size
        self.size_hover = size_hover
        self.cur_size = self.size
        self.rect = Rect(*self.rect_pos, *self.size)
        self.border_radius = border_radius
        self.text_surface = self.font.render(self.content, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=pos)

    def render(self, surface: Surface) -> None:
        pg.draw.rect(surface, self.cur_color, self.rect, border_radius=self.border_radius)
        surface.blit(self.text_surface, self.text_rect)

    def handle_hover(self, event: any) -> None:
        if self.rect.collidepoint(event.pos):
            self.cur_font_size = self.font_size_hover
            self.cur_color = self.hover_color
            self.cur_size  = self.size_hover
        else:
            self.cur_font_size = self.font_size
            self.cur_color = self.color
            self.cur_size = self.size
        self.font = Font(FONT_DIR + self.font_filename, self.cur_font_size)
        self.text_surface = self.font.render(self.content, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        self.rect_pos = (self.pos[0] - self.cur_size[0] // 2, self.pos[1] - self.cur_size[1] // 2)
        self.rect = Rect(*self.rect_pos, *self.cur_size)
