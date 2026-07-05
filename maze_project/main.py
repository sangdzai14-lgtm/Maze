"""Entry point for the maze solver application.

This file initializes the application configuration, loads the maze,
and starts the visualizer. The solver is invoked from here when the
MVC-style project components are integrated.
"""

import argparse
from config import MAZE_FILE_PATH
from maze import Maze, create_maze
from solver import Solver
from visualizer import run_visualizer


def parse_arguments() -> tuple[int, int] | None:
    """Parse command-line arguments for maze size.

    This avoids requiring interactive input when the terminal is read-only.
    If dimensions are not provided, the application falls back to loading
    the maze from the asset file.
    """
    parser = argparse.ArgumentParser(description="Run the maze solver.")
    parser.add_argument(
        "rows",
        type=int,
        nargs="?",
        help="Number of maze rows (minimum 3).",
    )
    parser.add_argument(
        "cols",
        type=int,
        nargs="?",
        help="Number of maze columns (minimum 3).",
    )
    args = parser.parse_args()

    if args.rows is None or args.cols is None:
        return None

    if args.rows < 3 or args.cols < 3:
        raise ValueError("Maze dimensions must be at least 3x3.")

    return args.rows, args.cols


def get_reachable_endpoint(rows: int, cols: int) -> tuple[int, int]:
    """Return a reachable end coordinate for maze generation.

    The maze carving algorithm produces walkable cells at odd indices.
    For even dimensions, the default `rows - 2` or `cols - 2` may be even
    and therefore not reachable. This helper adjusts the end position to
    the nearest odd coordinate.
    """
    end_row = rows - 2
    end_col = cols - 2

    if end_row % 2 == 0:
        end_row -= 1
    if end_col % 2 == 0:
        end_col -= 1

    return end_row, end_col


def main() -> None:
    """Run the maze solver application lifecycle."""
    maze = Maze()
    size = parse_arguments()

    if size is not None:
        rows, cols = size
        maze.grid = create_maze(rows, cols)
        maze.start = (1, 1)
        maze.end = get_reachable_endpoint(rows, cols)
    else:
        maze.load_from_file(MAZE_FILE_PATH)

    if maze.start is None or maze.end is None:
        print("Start or end position could not be determined.")
        return

    solver = Solver(maze)
    path, visited_nodes = solver.bfs(maze.grid, maze.start, maze.end)

    if not path:
        print("No path was found in the generated maze.")

    run_visualizer(maze.grid, visited_nodes, path, maze.start, maze.end)


if __name__ == "__main__":
    main()
