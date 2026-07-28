"""
Main entry point for the Maze Application.
Handles user input, local maze generation, and algorithm execution.
"""

import sys
from maze import Maze
from solver import Solver
from visualizer import run_visualizer

def get_input():
    """Gets maze dimensions and algorithm choice from terminal."""
    print("=== LOCAL MAZE GENERATOR & SOLVER ===")
    try:
        width = int(input("Enter Width (e.g., 31): ") or 31)
        height = int(input("Enter Height (e.g., 31): ") or 31)
        print("\nChoose Algorithm:")
        print("1. BFS (Breadth-First Search)")
        print("2. DFS (Depth-First Search)")
        choice = input("Choice (1-2) [Default: 1]: ").strip()

        algo_map = {"1": "BFS", "2": "DFS"}
        algo = algo_map.get(choice, "BFS")

        return width, height, algo
    except ValueError:
        print("Invalid input. Using defaults.")
        return 31, 31, "BFS"

def main():
    width, height, algo = get_input()

    # Initialize and generate maze locally
    maze_obj = Maze(height, width)
    print(f"Generating {maze_obj.cols}x{maze_obj.rows} maze...")
    maze_obj.generate()

    # Solve using selected algorithm
    solver = Solver(maze_obj)
    print(f"Solving with {algo}...")

    if algo == "DFS":
        path, visited = solver.dfs(maze_obj.grid, maze_obj.start, maze_obj.end)
    else:
        path, visited = solver.bfs(maze_obj.grid, maze_obj.start, maze_obj.end)

    # Start visualization
    run_visualizer(maze_obj.grid, visited, path, maze_obj.start, maze_obj.end, algo)

if __name__ == "__main__":
    main()
