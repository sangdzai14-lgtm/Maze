"""
Solver Module: Contains pathfinding algorithms.
Includes BFS (Breadth-First Search) and DFS (Depth-First Search) implementations.
"""

from __future__ import annotations
from collections import deque
from typing import Deque, Dict, List, Tuple
from maze import Maze

# Type definitions for clarity
MazeGrid = List[List[int]]
Position = Tuple[int, int]

def reconstruct_path(
    parent: Dict[Position, Position],
    start: Position,
    end: Position,
) -> List[Position]:
    """
    Traces back the path from end to start using parent pointers.
    """
    if end == start:
        return [start]

    if end not in parent:
        return []

    path: List[Position] = [end]
    current = end

    while current != start:
        if current not in parent:
            return []
        current = parent[current]
        path.append(current)

    path.reverse()
    return path


class Solver:
    """Class containing maze-solving logic."""

    def __init__(self, maze: Maze) -> None:
        self.maze = maze

    def dfs(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> Tuple[List[Position], List[Position]]:
        """
        Depth-First Search (DFS) algorithm.
        Uses a Stack (LIFO) structure.
        DFS explores as deep as possible before backtracking.
        """
        stack: List[Position] = [start]
        visited: set[Position] = {start}
        visited_nodes: List[Position] = []
        parent: Dict[Position, Position] = {}

        while stack:
            current = stack.pop()
            visited_nodes.append(current)

            if current == end:
                break

            for neighbor in self._get_neighbors(current, maze):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    stack.append(neighbor)

        path = reconstruct_path(parent, start, end)
        return path, visited_nodes

    def bfs(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> Tuple[List[Position], List[Position]]:
        """
        Breadth-First Search (BFS) algorithm.
        Uses a Queue (FIFO) structure.
        BFS guarantees finding the shortest path in an unweighted grid.
        """
        queue: Deque[Position] = deque([start])
        visited: set[Position] = {start}
        visited_nodes: List[Position] = []
        parent: Dict[Position, Position] = {}

        while queue:
            current = queue.popleft()
            visited_nodes.append(current)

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
        """Returns valid neighbor positions (not walls and within bounds)."""
        row, col = position
        neighbors: List[Position] = []
        # Directions: Up, Down, Left, Right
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

    def _is_inside_maze(self, row: int, col: int, maze: MazeGrid) -> bool:
        """Checks if coordinates are within grid boundaries."""
        return 0 <= row < len(maze) and 0 <= col < len(maze[0])

    def _is_walkable(self, value: int | str) -> bool:
        """Checks if a cell is a path (0)."""
        return str(value) == "0"
