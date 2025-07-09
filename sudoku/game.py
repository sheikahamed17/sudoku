from .board import Board
from .solver import Solver

class Game:
    def __init__(self, board):
        self.board = Board(board)
        self.solver = Solver(self.board)

    def start(self):
        self.solver.solve()

    def get_board(self):
        return self.board
