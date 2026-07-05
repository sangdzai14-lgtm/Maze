"""Solver module for pathfinding algorithms.

This module implements breadth-first search (BFS) to solve a maze. The
solver works on a 2D grid where each cell is either a wall or an open
path. The BFS function returns both the computed path and the visited
node order for analysis or animation.

Pseudo Code
-----------
1. Create a queue and add the start position.
2. Mark the start position as visited.
3. While the queue is not empty:
4.     Pop the current cell from the queue.
5.     If the current cell is the end, stop searching.
6.     For each neighbor of the current cell:
7.         If the neighbor is not visited and is not a wall:
8.             Mark it visited, record its parent, and enqueue it.
9. Reconstruct the path from end back to start using the parent map.
"""

from __future__ import annotations

from collections import deque
from typing import Deque, Dict, List, Tuple

from maze import Maze


MazeGrid = list[list[int | str]]
Position = tuple[int, int]


def reconstruct_path(
    parent: Dict[Position, Position],
    start: Position,
    end: Position,
) -> List[Position]:
    """Reconstruct the path from end to start using parent pointers.

    Args:
        parent: A dictionary mapping each visited position to the position
            from which it was discovered.
        start: The starting coordinate as (row, column).
        end: The ending coordinate as (row, column).

    Returns:
        A list of positions starting at `start` and ending at `end`.
        If the end position is not reachable from the start, an empty list
        is returned.

    The parent dictionary is built during BFS so that each node knows the
    position from which it was first reached. By following these pointers
    backward from the end node to the start node, we can reconstruct the
    shortest path found by BFS.

    Example:
        >>> parent = {(1, 1): (0, 1), (1, 2): (1, 1)}
        >>> reconstruct_path(parent, (0, 1), (1, 2))
        [(0, 1), (1, 1), (1, 2)]
    """
    if end == start:
        return [start]

    if end not in parent:
        return []

    path: List[Position] = [end]
    current = end

    while current != start:
        # IMPORTANT: If a parent is missing, the path cannot be reconstructed.
        if current not in parent:
            return []

        current = parent[current]
        path.append(current)

    path.reverse()
    return path


class Solver:
    """Encapsulate maze-solving logic."""

    def __init__(self, maze: Maze) -> None:
        """Initialize the solver with a maze instance."""
        self.maze = maze

    def find_path(self) -> List[Position]:
        """Find a path from the maze start to the end.

        This method calls the BFS implementation and returns only the
        computed path. The BFS algorithm internally tracks visited nodes
        and parent pointers.
        """
        if self.maze.start is None or self.maze.end is None:
            return []

        path, _ = self.bfs(self.maze.grid, self.maze.start, self.maze.end)
        return path

    def bfs(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> tuple[List[Position], List[Position]]:
        """Perform breadth-first search on a 2D maze.

        Args:
            maze: A 2D grid where 0 or "0" means open path and 1 or "1"
                means a wall.
            start: The starting coordinate as (row, column).
            end: The ending coordinate as (row, column).

        Returns:
            A tuple containing:
            - path: Ordered list of positions from start to end.
            - visited_nodes: List of positions visited in BFS order.

        The BFS algorithm uses a queue to explore nodes layer by layer.
        It tracks visited positions in a set to avoid revisiting them.
        The parent mapping stores how each node was reached so the final
        path can be reconstructed from end to start.
        """
        queue: Deque[Position] = deque()
        queue.append(start)

        visited: set[Position] = {start}
        visited_nodes: List[Position] = []
        parent: Dict[Position, Position] = {}

        # IMPORTANT: Explore nodes in FIFO order to guarantee shortest path.
        while queue:
            current = queue.popleft()
            visited_nodes.append(current)

            # IMPORTANT: Stop early when the end is reached.
            if current == end:
                break

            for neighbor in self._get_neighbors(current, maze):
                if neighbor in visited:
                    continue

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

        path = reconstruct_path(parent, start, end)
        return path, visited_nodes

    def _get_neighbors(
        self,
        position: Position,
        maze: MazeGrid,
    ) -> List[Position]:
        """Return valid neighbor positions for a maze cell."""
        row, col = position
        neighbors: List[Position] = []
        candidate_steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for d_row, d_col in candidate_steps:
            next_row = row + d_row
            next_col = col + d_col

            if not self._is_inside_maze(next_row, next_col, maze):
                continue

            if not self._is_walkable(maze[next_row][next_col]):
                continue

            neighbors.append((next_row, next_col))

        return neighbors

    def _is_inside_maze(
        self,
        row: int,
        col: int,
        maze: MazeGrid,
    ) -> bool:
        """Check whether a coordinate is inside the maze bounds."""
        return 0 <= row < len(maze) and 0 <= col < len(maze[0])

    def _is_walkable(self, value: int | str) -> bool:
        """Return True if a maze cell is open for traversal."""
        return str(value) != "1"

