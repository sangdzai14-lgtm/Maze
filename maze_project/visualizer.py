"""Pygame visualization functions for BFS maze solving.

This module renders the maze and animates BFS exploration. It displays
start/end nodes, visited nodes, and the final shortest path using
separate helper functions.
"""

from __future__ import annotations

import pygame
from typing import List, Tuple

from config import (
    ANIMATION_DELAY_MS,
    BACKGROUND_COLOR,
    CELL_SIZE,
    END_COLOR,
    FPS,
    PATH_COLOR,
    SOLUTION_COLOR,
    START_COLOR,
    VISITED_COLOR,
    WALL_COLOR,
)

MazeMatrix = list[list[int | str]]
Position = tuple[int, int]


def draw_grid(surface: pygame.Surface, rows: int, cols: int, cell_size: int) -> None:
    """Draw grid lines on top of the maze cells."""
    width = cols * cell_size
    height = rows * cell_size

    for x in range(0, width + 1, cell_size):
        pygame.draw.line(surface, (180, 180, 180), (x, 0), (x, height))

    for y in range(0, height + 1, cell_size):
        pygame.draw.line(surface, (180, 180, 180), (0, y), (width, y))


def draw_cell(surface: pygame.Surface, position: Position, color: Tuple[int, int, int], cell_size: int) -> None:
    """Draw a single cell at the given maze coordinates."""
    row, col = position
    rect = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)
    pygame.draw.rect(surface, color, rect)


def draw_maze(surface: pygame.Surface, maze: MazeMatrix, cell_size: int) -> None:
    """Draw every cell in the maze using wall and empty cell colors."""
    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):
            if str(cell) == "1":
                color = WALL_COLOR
            else:
                color = PATH_COLOR

            draw_cell(surface, (row_index, col_index), color, cell_size)


def draw_start_end(surface: pygame.Surface, start: Position, end: Position, cell_size: int) -> None:
    """Highlight the start and end positions on the maze."""
    draw_cell(surface, start, START_COLOR, cell_size)
    draw_cell(surface, end, END_COLOR, cell_size)


def animate_bfs(
    surface: pygame.Surface,
    maze: MazeMatrix,
    visited_nodes: List[Position],
    start: Position,
    end: Position,
    cell_size: int,
) -> None:
    """Animate BFS exploration by drawing visited nodes one by one."""
    # VISUALIZATION STEP: Draw the maze base and key nodes before animation.
    draw_maze(surface, maze, cell_size)
    draw_grid(surface, len(maze), len(maze[0]), cell_size)
    draw_start_end(surface, start, end, cell_size)
    pygame.display.flip()

    for node in visited_nodes:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # VISUALIZATION STEP: Mark this node as visited and refresh display.
        draw_cell(surface, node, VISITED_COLOR, cell_size)
        draw_start_end(surface, start, end, cell_size)
        draw_grid(surface, len(maze), len(maze[0]), cell_size)
        pygame.display.flip()

        pygame.time.delay(ANIMATION_DELAY_MS)


def show_final_path(
    surface: pygame.Surface,
    maze: MazeMatrix,
    path: List[Position],
    start: Position,
    end: Position,
    cell_size: int,
) -> None:
    """Draw the final path found by BFS on top of the maze."""
    draw_maze(surface, maze, cell_size)
    draw_grid(surface, len(maze), len(maze[0]), cell_size)

    for position in path:
        draw_cell(surface, position, SOLUTION_COLOR, cell_size)

    draw_start_end(surface, start, end, cell_size)
    pygame.display.flip()


def run_visualizer(
    maze: MazeMatrix,
    visited_nodes: List[Position],
    path: List[Position],
    start: Position,
    end: Position,
    cell_size: int = CELL_SIZE,
) -> None:
    """Run the Pygame window and animate BFS results."""
    pygame.init()

    rows = len(maze)
    cols = len(maze[0]) if rows else 0
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size))
    pygame.display.set_caption("Maze BFS Visualization")
    clock = pygame.time.Clock()

    animate_bfs(screen, maze, visited_nodes, start, end, cell_size)
    show_final_path(screen, maze, path, start, end, cell_size)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        clock.tick(FPS)

    pygame.quit()
