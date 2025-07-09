from .board import Board

class Solver:
    def __init__(self, board):
        self.board = board

    def solve(self):
        find = self.board.find_empty()
        if not find:
            return True
        else:
            row, col = find

        for i in range(1, 10):
            if self.board.is_valid(i, (row, col)):
                self.board.board[row][col] = i

                if self.solve():
                    return True

                self.board.board[row][col] = 0

        return False

    def get_board(self):
        return self.board
