"""
Visualizer Module: Handles UI, Animations, and Mini-game logic.
Redesigned for professional English codebase.
"""

from __future__ import annotations
import pygame
from typing import List, Tuple
from config import (
    PATH_COLOR, START_COLOR, END_COLOR, WALL_COLOR,
    LINE_COLOR, SOLUTION_COLOR, FPS, ANIMATION_DELAY_MS
)

pygame.font.init()
FONT_S = pygame.font.SysFont('Arial', 18)
FONT_L = pygame.font.SysFont('Arial', 48, bold=True)
FONT_M = pygame.font.SysFont('Arial', 24, bold=True)

def draw_status(surface: pygame.Surface, text: str):
    """Draws a status bar at the bottom of the window."""
    rect = pygame.Rect(0, surface.get_height() - 40, surface.get_width(), 40)
    pygame.draw.rect(surface, (20, 20, 20), rect)
    txt = FONT_S.render(text, True, (200, 200, 200))
    surface.blit(txt, txt.get_rect(center=(surface.get_width()//2, surface.get_height()-20)))

def draw_win_popup(surface: pygame.Surface):
    """Displays a stylized victory overlay."""
    overlay = pygame.Surface((surface.get_width(), surface.get_height() - 40))
    overlay.set_alpha(180); overlay.fill((0, 0, 0))
    surface.blit(overlay, (0, 0))

    box_w, box_h = 400, 200
    box_rect = pygame.Rect((surface.get_width()-box_w)//2, (surface.get_height()-40-box_h)//2, box_w, box_h)
    pygame.draw.rect(surface, (255, 215, 0), box_rect, 4, border_radius=15)
    pygame.draw.rect(surface, (30, 30, 30), box_rect.inflate(-4, -4), border_radius=15)

    msg = FONT_L.render("YOU WIN!", True, (255, 215, 0))
    surface.blit(msg, msg.get_rect(center=(surface.get_width()//2, box_rect.centery - 30)))
    sub = FONT_M.render("Press 'X' to exit", True, (200, 200, 200))
    surface.blit(sub, sub.get_rect(center=(surface.get_width()//2, box_rect.centery + 40)))

def draw_maze(surface: pygame.Surface, maze: list, size: int):
    """Renders the maze grid with thin lines."""
    surface.fill(PATH_COLOR)
    rows, cols = len(maze), len(maze[0])
    for r in range(rows):
        for c in range(cols):
            if str(maze[r][c]) == "1":
                x, y = c * size, r * size
                cx, cy = x + size // 2, y + size // 2
                if c + 1 < cols and str(maze[r][c+1]) == "1":
                    pygame.draw.line(surface, LINE_COLOR, (cx, cy), (cx + size, cy), 1)
                if r + 1 < rows and str(maze[r+1][c]) == "1":
                    pygame.draw.line(surface, LINE_COLOR, (cx, cy), (cx, cy + size), 1)

def draw_entities(surface: pygame.Surface, p_pos: list, end: tuple, size: int):
    """Renders player and goal."""
    ex, ey = end[1]*size + size//2, end[0]*size + size//2
    pygame.draw.circle(surface, (100, 100, 100), (ex, ey), max(2, size//2 - 1))
    px, py = p_pos[1]*size + 1, p_pos[0]*size + 1
    pygame.draw.rect(surface, START_COLOR, (px, py, size-2, size-2))

def run_visualizer(maze, visited, path, start, end, algo_name):
    pygame.init()
    rows, cols = len(maze), len(maze[0])
    size = max(6, min(1200 // cols, 800 // rows))
    screen = pygame.display.set_mode((cols * size, rows * size + 40))
    pygame.display.set_caption("Maze Pro - Developer Edition")
    clock = pygame.time.Clock()

    p_pos = list(start)
    won = False
    solving = False
    step = 0
    show_sol = False

    while True:
        draw_maze(screen, maze, size)

        if solving:
            step = min(step + 5, len(visited))
            for i in range(step):
                node = visited[i]
                pygame.draw.rect(screen, (40, 40, 100), (node[1]*size, node[0]*size, size, size))
            if step >= len(visited): show_sol = True

        if show_sol and path:
            pts = [(c*size + size//2, r*size + size//2) for r, c in path]
            if len(pts) > 1: pygame.draw.lines(screen, (255, 255, 255), False, pts, 1)

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); return
            if event.type == pygame.KEYDOWN:
                if not won and not solving:
                    nr, nc = p_pos
                    if event.key == pygame.K_UP: nr -= 1
                    elif event.key == pygame.K_DOWN: nr += 1
                    elif event.key == pygame.K_LEFT: nc -= 1
                    elif event.key == pygame.K_RIGHT: nc += 1
                    if 0 <= nr < rows and 0 <= nc < cols and str(maze[nr][nc]) == "0":
                        p_pos = [nr, nc]
                    if tuple(p_pos) == end: won = True
                if event.key == pygame.K_a: solving = True

        draw_entities(screen, p_pos, end, size)

        if won:
            draw_status(screen, "GOAL REACHED!")
            draw_win_popup(screen)
        elif solving:
            draw_status(screen, f"Auto-solving with {algo_name}...")
        else:
            draw_status(screen, "ARROWS: Move | 'A': Auto-Solve")

        pygame.display.flip()
        clock.tick(FPS)
