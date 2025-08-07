import sys

import pygame as pg

from board import Board
from lobby import Lobby
from options import Options
from bot import Bot
from Bots.random_bot.random_ai import RandomEngine
from Bots.greedy_bot.greedy_ai import GreedyEngine
from Bots.greedy_bot.minimax_ai import MinimaxEngine
from Bots.greedy_bot.ABprunning_ai import ABPrunningEngine
from Bots.MCTS_bot.mcts_ai import MCTSEngine
from constants import GAME_BG_COLOR, GREEN, RED

class Game:
    SCREEN_SIZE = (1000, 720)

    ZERO = 0
    ONE = 1
    TWO = 2
    THREE = 3
     
    def __init__(self) -> None:
        pg.init()
        pg.font.init()

        self.screen_width, self.screen_height = self.SCREEN_SIZE
        self.screen = pg.display.set_mode(self.SCREEN_SIZE)
        pg.display.set_caption('Chinese Chess')
        self.clock = pg.time.Clock()

        self.is_start_game = self.ZERO

        self.board = Board()
        self.lobby = Lobby(self)
        self.options = Options(self.board, self)

        self.bot = Bot(ABPrunningEngine(max_depth=2))

    def run(self) -> None:
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit() 
                if event.type == pg.MOUSEBUTTONDOWN:
                    if self.is_start_game == self.ONE or self.is_start_game == self.TWO:
                        self.board.handle_click(event.pos)
                    if self.is_start_game == self.THREE and self.board.turn == RED:
                        self.board.handle_click(event.pos)
                
                self.lobby.handle_buttons(event)
                self.options.handle_buttons(event)

            if self.is_start_game:
                self.screen.fill(GAME_BG_COLOR)
                self.board.render(self.screen)
                self.options.render(self.screen)
            else:
                self.lobby.render(self.screen)
            
            if self.is_start_game == self.THREE and \
               self.board.is_start and \
               self.board.turn == GREEN:
                self.bot.move(self.board)
                    
            pg.display.flip()
            pg.display.update()

            self.clock.tick(60)

Game().run()