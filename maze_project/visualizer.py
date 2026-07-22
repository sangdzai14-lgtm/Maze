"""
Module Visualizer: Them hieu ung Pop-up khi chien thang.
"""

from __future__ import annotations
import pygame
from typing import List, Tuple
from config import (
    PATH_COLOR, START_COLOR, END_COLOR, WALL_COLOR,
    LINE_COLOR, VISITED_COLOR, SOLUTION_COLOR, FPS, ANIMATION_DELAY_MS
)

pygame.font.init()
# Font cho thanh trang thai
FONT_SMALL = pygame.font.SysFont('sans-serif', 18, bold=True)
# Font cho bảng thông báo chiến thắng
FONT_LARGE = pygame.font.SysFont('Arial', 48, bold=True)
FONT_MEDIUM = pygame.font.SysFont('Arial', 24, bold=True)

def draw_status_bar(surface: pygame.Surface, text: str):
    bar_rect = pygame.Rect(0, surface.get_height() - 40, surface.get_width(), 40)
    pygame.draw.rect(surface, (20, 20, 20), bar_rect)
    text_obj = FONT_SMALL.render(text, True, (200, 200, 200))
    text_rect = text_obj.get_rect(center=(surface.get_width() // 2, surface.get_height() - 20))
    surface.blit(text_obj, text_rect)

def draw_win_popup(surface: pygame.Surface):
    """Ve mot lop phu mo va bang thong bao Winner."""
    # 1. Tao lop phu mau den trong suot (Overlay)
    overlay = pygame.Surface((surface.get_width(), surface.get_height() - 40))
    overlay.set_alpha(180) # Do trong suot (0-255)
    overlay.fill((0, 0, 0))
    surface.blit(overlay, (0, 0))

    # 2. Ve bang thong bao (Popup Box)
    box_width, box_height = 400, 200
    box_rect = pygame.Rect(
        (surface.get_width() - box_width) // 2,
        (surface.get_height() - 40 - box_height) // 2,
        box_width, box_height
    )
    # Ve vien vang cho bang
    pygame.draw.rect(surface, (255, 215, 0), box_rect, 4, border_radius=15)
    # Ve nen đen cho bang
    pygame.draw.rect(surface, (30, 30, 30), box_rect.inflate(-4, -4), border_radius=15)

    # 3. Ve chu "YOU WIN" ruc ro
    win_text = FONT_LARGE.render("YOU WIN!", True, (255, 215, 0))
    win_rect = win_text.get_rect(center=(surface.get_width() // 2, box_rect.centery - 30))
    surface.blit(win_text, win_rect)

    # 4. Ve huong dan thoat
    sub_text = FONT_MEDIUM.render("Press 'X' to exit game", True, (200, 200, 200))
    sub_rect = sub_text.get_rect(center=(surface.get_width() // 2, box_rect.centery + 40))
    surface.blit(sub_text, sub_rect)

def draw_maze_base(surface: pygame.Surface, maze: list, cell_size: int):
    surface.fill(PATH_COLOR)
    rows, cols = len(maze), len(maze[0])
    for r in range(rows):
        for c in range(cols):
            if str(maze[r][c]) == "1":
                x, y = c * cell_size, r * cell_size
                cx, cy = x + cell_size // 2, y + cell_size // 2
                if c + 1 < cols and str(maze[r][c+1]) == "1":
                    pygame.draw.line(surface, LINE_COLOR, (cx, cy), (cx + cell_size, cy), 1)
                if r + 1 < rows and str(maze[r+1][c]) == "1":
                    pygame.draw.line(surface, LINE_COLOR, (cx, cy), (cx, cy + cell_size), 1)

def draw_markers(surface: pygame.Surface, player_pos: list, end: tuple, cell_size: int):
    ex, ey = end[1] * cell_size + cell_size // 2, end[0] * cell_size + cell_size // 2
    pygame.draw.circle(surface, (100, 100, 100), (ex, ey), max(2, cell_size // 2 - 1))
    px, py = player_pos[1] * cell_size + 1, player_pos[0] * cell_size + 1
    pygame.draw.rect(surface, START_COLOR, (px, py, cell_size - 2, cell_size - 2))

def run_visualizer(maze, visited_nodes, path, start, end, algorithm_name):
    pygame.init()
    rows, cols = len(maze), len(maze[0])
    cell_size = max(6, min(1200 // cols, 800 // rows))
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size + 40))
    pygame.display.set_caption("Maze Game - Challenge Yourself!")
    clock = pygame.time.Clock()

    player_pos = list(start)
    game_won = False
    auto_solving = False
    solve_step = 0
    show_final_path = False

    while True:
        draw_maze_base(screen, maze, cell_size)

        if auto_solving:
            if solve_step < len(visited_nodes):
                solve_step += 5
            else:
                show_final_path = True
            for i in range(min(solve_step, len(visited_nodes))):
                vn = visited_nodes[i]
                pygame.draw.rect(screen, (40, 40, 100), (vn[1]*cell_size, vn[0]*cell_size, cell_size, cell_size))

        if show_final_path and path:
            points = [(c*cell_size + cell_size//2, r*cell_size + cell_size//2) for r, c in path]
            if len(points) > 1: pygame.draw.lines(screen, (255, 255, 255), False, points, 1)

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); return
            if event.type == pygame.KEYDOWN:
                if not game_won and not auto_solving:
                    nr, nc = player_pos
                    if event.key == pygame.K_UP:    nr -= 1
                    elif event.key == pygame.K_DOWN:  nr += 1
                    elif event.key == pygame.K_LEFT:  nc -= 1
                    elif event.key == pygame.K_RIGHT: nc += 1

                    if 0 <= nr < rows and 0 <= nc < cols and str(maze[nr][nc]) != "1":
                        player_pos = [nr, nc]
                    if tuple(player_pos) == end: game_won = True

                if event.key == pygame.K_a: auto_solving = True

        draw_markers(screen, player_pos, end, cell_size)

        if game_won:
            draw_status_bar(screen, "CHICKEN DINNER! You found the way.")
            draw_win_popup(screen) # Hien thi Pop-up chien thang
        elif auto_solving:
            status = f"Auto-solving with {algorithm_name}..." if not show_final_path else "Algorithm Solved!"
            draw_status_bar(screen, status)
        else:
            draw_status_bar(screen, "ARROWS to move | 'A' for Auto-Solve")

        pygame.display.flip()
        clock.tick(FPS)
