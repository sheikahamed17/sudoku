import tkinter as tk
from tkinter import messagebox
from .game import Game

class SudokuUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku")
        self.root.configure(bg="#f0f0f0")
        self.game = None
        self.cells = {}
        self.boards = [
            [
                [7, 8, 0, 4, 0, 0, 1, 2, 0],
                [6, 0, 0, 0, 7, 5, 0, 0, 9],
                [0, 0, 0, 6, 0, 1, 0, 7, 8],
                [0, 0, 7, 0, 4, 0, 2, 6, 0],
                [0, 0, 1, 0, 5, 0, 9, 3, 0],
                [9, 0, 4, 0, 6, 0, 0, 0, 5],
                [0, 7, 0, 3, 0, 0, 0, 1, 2],
                [1, 2, 0, 0, 0, 7, 4, 0, 0],
                [0, 4, 9, 2, 0, 6, 0, 0, 7]
            ],
            [
                [0, 0, 0, 6, 0, 0, 4, 0, 0],
                [7, 0, 0, 0, 0, 3, 6, 0, 0],
                [0, 0, 0, 0, 9, 1, 0, 8, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 5, 0, 1, 8, 0, 0, 0, 3],
                [0, 0, 0, 3, 0, 6, 0, 4, 5],
                [0, 4, 0, 2, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0]
            ]
        ]
        self.current_board_index = 0
        self.initial_board = None # Store the initial board
        self.create_widgets()
        self.new_game()

    def create_widgets(self):
        self.frame = tk.Frame(self.root, bg="#f0f0f0")
        self.frame.pack(padx=10, pady=10)

        self.canvas = tk.Canvas(self.frame, width=450, height=450, bg="white")
        self.canvas.grid(row=0, column=0, columnspan=9)

        for i in range(10):
            self.canvas.create_line(i * 50, 0, i * 50, 450, fill="#ccc", width=2 if i % 3 == 0 else 1)
            self.canvas.create_line(0, i * 50, 450, i * 50, fill="#ccc", width=2 if i % 3 == 0 else 1)

        for i in range(9):
            for j in range(9):
                self.cells[(i, j)] = tk.Entry(self.frame, width=2, font=("Arial", 24), justify="center", bd=0, highlightthickness=0)
                self.cells[(i, j)].place(x=j * 50 + 5, y=i * 50 + 5, width=40, height=40)

        self.button_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.button_frame.pack(pady=10)

        self.solve_button = tk.Button(self.button_frame, text="Solve", command=self.solve, font=("Arial", 12), bg="#4caf50", fg="white", relief="flat")
        self.solve_button.pack(side="left", padx=5)

        self.clear_button = tk.Button(self.button_frame, text="Clear", command=self.clear, font=("Arial", 12), bg="#f44336", fg="white", relief="flat")
        self.clear_button.pack(side="left", padx=5)

        self.new_game_button = tk.Button(self.button_frame, text="New Game", command=self.new_game, font=("Arial", 12), bg="#2196f3", fg="white", relief="flat")
        self.new_game_button.pack(side="left", padx=5)

        self.status_bar = tk.Label(self.root, text="", bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#f0f0f0")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def new_game(self):
        board = self.boards[self.current_board_index]
        self.current_board_index = (self.current_board_index + 1) % len(self.boards)
        self.initial_board = [row[:] for row in board] # Store a deep copy of the initial board
        self.game = Game(board)
        self.update_board()
        self.status_bar.config(text="New game started!")

    def update_board(self):
        for i in range(9):
            for j in range(9):
                self.cells[(i, j)].delete(0, tk.END)
                if self.game.get_board().board[i][j] != 0:
                    self.cells[(i, j)].insert(0, str(self.game.get_board().board[i][j]))
                    if self.initial_board[i][j] != 0: # Check against initial board
                        self.cells[(i, j)].config(state="readonly", fg="#333")
                    else:
                        self.cells[(i, j)].config(state="normal", fg="#666")
                else:
                    self.cells[(i, j)].config(state="normal", fg="#666")

    def solve(self):
        self.game.start()
        self.update_board()
        self.status_bar.config(text="Sudoku solved!")

    def clear(self):
        for i in range(9):
            for j in range(9):
                if self.initial_board[i][j] == 0: # Only clear if it was not part of the initial board
                    self.cells[(i, j)].delete(0, tk.END)
                    self.cells[(i, j)].config(state="normal", fg="#666") # Ensure it's editable
        self.status_bar.config(text="Board cleared!")
