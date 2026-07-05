"""Maze data structure and maze builder utilities.

This module defines a helper function to create a random maze matrix.
A maze uses a 2D list where 0 represents a walkable path and 1 represents
a wall. The module also includes the existing Maze class for file-based
loading and path marker lookup.
"""

from __future__ import annotations

import random
from typing import List, Tuple


MazeGrid = List[List[int]]
Position = Tuple[int, int]


class Maze:
    """Represent a 2D maze grid and provide input loading."""

    def __init__(self) -> None:
        """Initialize an empty maze grid."""
        self.grid: List[List[str]] = []
        self.start: Position | None = None
        self.end: Position | None = None

    def load_from_file(self, file_path: str) -> None:
        """Load maze layout from a text file.

        Each row is a line in the file, and each character is a cell.
        The method records start and end positions for the solver.
        """
        with open(file_path, "r", encoding="utf-8") as file:
            self.grid = [list(line.rstrip("\n")) for line in file]

        # The actual start/end detection is intentionally minimal in this skeleton.
        self.start = self._find_marker("S")
        self.end = self._find_marker("E")

    def _find_marker(self, marker: str) -> Position | None:
        """Find a specific marker in the maze grid."""
        for row_index, row in enumerate(self.grid):
            for col_index, cell in enumerate(row):
                if cell == marker:
                    return row_index, col_index
        return None


def create_maze(rows: int, cols: int) -> MazeGrid:
    """Create a simple random maze stored as a 2D matrix.

    A value of 0 means a walkable path, and 1 means a solid wall.
    The generated maze uses a randomized depth-first search algorithm to
    carve a simple path structure through the grid.

    Args:
        rows: Number of rows in the output maze matrix.
        cols: Number of columns in the output maze matrix.

    Returns:
        A 2D list of integers representing the maze layout.
    """
    if rows < 3 or cols < 3:
        raise ValueError("Maze dimensions must be at least 3x3")

    # Create a grid filled entirely with walls.
    maze: MazeGrid = [[1 for _ in range(cols)] for _ in range(rows)]

    # Start carving from the first odd coordinate to keep walls between paths.
    start_row, start_col = 1, 1
    maze[start_row][start_col] = 0
    stack: List[Position] = [(start_row, start_col)]

    # Cardinal directions moved in steps of two so that walls remain between cells.
    directions: List[Position] = [(0, 2), (0, -2), (2, 0), (-2, 0)]

    while stack:
        current_row, current_col = stack[-1]
        neighbors: List[Tuple[int, int, int, int]] = []

        # Collect unvisited neighbor cells two steps away.
        for d_row, d_col in directions:
            next_row = current_row + d_row
            next_col = current_col + d_col
            if (
                0 < next_row < rows
                and 0 < next_col < cols
                and maze[next_row][next_col] == 1
            ):
                neighbors.append((next_row, next_col, d_row, d_col))

        if neighbors:
            next_row, next_col, d_row, d_col = random.choice(neighbors)

            # Remove the wall between the current cell and the chosen neighbor.
            wall_row = current_row + d_row // 2
            wall_col = current_col + d_col // 2
            maze[wall_row][wall_col] = 0
            maze[next_row][next_col] = 0

            # Continue carving from the newly visited cell.
            stack.append((next_row, next_col))
        else:
            # Backtrack when no unvisited neighbors remain.
            stack.pop()

    return maze
