import tkinter as tk
from sudoku.ui import SudokuUI

if __name__ == "__main__":
    root = tk.Tk()
    ui = SudokuUI(root)
    root.mainloop()
