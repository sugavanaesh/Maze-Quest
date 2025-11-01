# to run: python main.py
import random
# ---- MAZE CLASS -----
class Maze:
    def __init__(self, rows=10, cols=10):
        self.rows = rows
        self.cols = cols
        self.grid = [['#' for _ in range(cols)] for _ in range(rows)]
        self.start = (0, 0)
        self.end = (rows - 1, cols - 1)
        self.generate_maze()
        self.grid[self.start[0]][self.start[1]] = 'S'
        self.grid[self.end[0]][self.end[1]] = 'E'

    #  -- MAZE GENERATION USING RECURSIVE BACKTRACKING -----
    def generate_maze(self):
        self.grid = [['#' for _ in range(self.cols)] for _ in range(self.rows)]

        def carve(x, y):
            directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
            random.shuffle(directions)
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.rows and 0 <= ny < self.cols and self.grid[nx][ny] == '#':
                    self.grid[x + dx // 2][y + dy // 2] = ' '
                    self.grid[nx][ny] = ' '
                    carve(nx, ny)

        self.grid[0][0] = ' '
        carve(0, 0)
        self.grid[self.end[0]][self.end[1]] = ' '

    # ---- VALIDATE MOVE -----
    def is_valid_move(self, x, y):
        return 0 <= x < self.rows and 0 <= y < self.cols and self.grid[x][y] != '#'

    # ---- DISPLAY MAZE -----
    def display(self):
        for row in self.grid:
            print(''.join(row))
