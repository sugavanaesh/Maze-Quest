# to run: python main.py
from maze import Maze

# ---- MAZE GAME CLASS -----
class Maze_Game:
    def __init__(self, rows=10, cols=10):
        self.maze = Maze(rows, cols)
        self.player_pos = list(self.maze.start)
        self.moves = 0
        self.wall_hits = 0

    # ---- MOVE PLAYER -----
    def move(self, direction):
        x, y = self.player_pos
        if direction == "Up":
            nx, ny = x - 1, y
        elif direction == "Down":
            nx, ny = x + 1, y
        elif direction == "Left":
            nx, ny = x, y - 1
        elif direction == "Right":
            nx, ny = x, y + 1
        else:
            return False, "Invalid Move"

        # Check if move is valid
        if self.maze.is_valid_move(nx, ny):
            self.player_pos = [nx, ny]
            self.moves += 1
            if (nx, ny) == self.maze.end:
                return True, "Congratulations! You reached the end!"
            return True, "Moved"
        else:
            self.wall_hits += 1
            return False, "You hit a wall!"
