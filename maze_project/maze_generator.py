"""
Standalone Maze Generator Tool.
This script demonstrates the Recursive Backtracking algorithm in isolation.
Run this file to see how a maze is generated step-by-step.
"""

import random
import os
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_maze_standalone(rows: int, cols: int):
    # Ensure dimensions are odd
    rows = rows if rows % 2 != 0 else rows + 1
    cols = cols if cols % 2 != 0 else cols + 1

    # 1. Initialize grid with walls (1)
    grid = [[1 for _ in range(cols)] for _ in range(rows)]

    # 2. Start point
    start = (1, 1)
    grid[start[0]][start[1]] = 0
    stack = [start]
    visited = {start}


    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    print(f"Generating {cols}x{rows} maze...")

    while stack:
        curr_r, curr_c = stack[-1]
        neighbors = []

        for dr, dc in directions:
            nr, nc = curr_r + dr, curr_c + dc
            if 0 < nr < rows - 1 and 0 < nc < cols - 1 and (nr, nc) not in visited:
                neighbors.append((nr, nc, dr, dc))

        if neighbors:
            nr, nc, dr, dc = random.choice(neighbors)

            # Carve path: Remove wall between current and chosen neighbor
            grid[curr_r + dr // 2][curr_c + dc // 2] = 0
            grid[nr][nc] = 0

            visited.add((nr, nc))
            stack.append((nr, nc))
        else:
            stack.pop()

    # 3. Add End point
    grid[rows - 2][cols - 2] = 0
    return grid

def print_maze(grid):
    for row in grid:
        line = "".join(["██" if cell == 1 else "  " for cell in row])
        print(line)

if __name__ == "__main__":
    # Example generation
    maze = generate_maze_standalone(15, 25)
    print_maze(maze)
    print("\nLocal Maze Generation Complete.")
