# Sudoku

A desktop Sudoku board with a built-in solver, written in Python with Tkinter. It uses only the standard library.

## Run it

```bash
git clone https://github.com/sheikahamed17/sudoku.git
cd sudoku
python main.py
```

You need Python 3 with Tkinter. It comes with Python on Windows; on Debian or Ubuntu, run `sudo apt install python3-tk`.

## What it does

- **New Game** switches between two built-in puzzles.
- **Solve** fills in the whole board.
- **Clear** empties the cells that weren't part of the puzzle.

## How the solver works

It uses backtracking. Find the first empty cell, try each number from 1 to 9 that breaks no rule, and move on. If a cell has no number left, go back and change the one before it. Both built-in puzzles solve in well under a second.

| File | What it does |
|---|---|
| `sudoku/board.py` | The grid: finds empty cells and checks the row, column and box rules |
| `sudoku/solver.py` | The backtracking solver |
| `sudoku/game.py` | Connects a board to its solver |
| `sudoku/ui.py` | The Tkinter window |

## Not there yet

Numbers you type aren't checked, and **Solve** works from the original puzzle, not from your entries.

## License

MIT
