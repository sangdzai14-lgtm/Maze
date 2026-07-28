"""
Maze generation and data structures.
Implements Recursive Backtracking to generate a perfect maze locally.
"""

from __future__ import annotations
import random
from typing import List, Tuple

Position = Tuple[int, int]

class Maze:
    """Represents a 2D maze grid."""
    def __init__(self, rows: int, cols: int):
        self.rows = rows if rows % 2 != 0 else rows + 1
        self.cols = cols if cols % 2 != 0 else cols + 1
        # Initialize grid with all walls (1)
        self.grid = [[1 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start = (1, 1)
        self.end = (self.rows - 2, self.cols - 2)

    def generate(self):
        """Generates a maze using Recursive Backtracking algorithm."""
        stack = [self.start]
        self.grid[self.start[0]][self.start[1]] = 0
        visited = {self.start}

        while stack:
            curr_r, curr_c = stack[-1]
            neighbors = []

            # Check neighbors 2 cells away
            for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                nr, nc = curr_r + dr, curr_c + dc
                if 0 < nr < self.rows - 1 and 0 < nc < self.cols - 1 and (nr, nc) not in visited:
                    neighbors.append((nr, nc, dr, dc))

            if neighbors:
                nr, nc, dr, dc = random.choice(neighbors)
                # Remove wall between current and neighbor
                self.grid[curr_r + dr // 2][curr_c + dc // 2] = 0
                self.grid[nr][nc] = 0
                visited.add((nr, nc))
                stack.append((nr, nc))
            else:
                stack.pop()

        # Ensure start and end are walkable
        self.grid[self.start[0]][self.start[1]] = 0
        self.grid[self.end[0]][self.end[1]] = 0
