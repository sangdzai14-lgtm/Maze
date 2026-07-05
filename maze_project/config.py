"""Configuration settings for the maze solver project."""

from pathlib import Path


MAZE_FILE_PATH = str(Path(__file__).resolve().parent / "assets" / "maze.txt")
CELL_SIZE = 24
WALL_COLOR = (0, 0, 0)
PATH_COLOR = (255, 255, 255)
START_COLOR = (0, 200, 0)
END_COLOR = (200, 0, 0)
VISITED_COLOR = (240, 230, 140)
SOLUTION_COLOR = (0, 128, 255)
BACKGROUND_COLOR = (50, 50, 50)
FPS = 30
ANIMATION_DELAY_MS = 50
