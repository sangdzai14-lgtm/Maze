import pygame
import random

pygame.init()

CELL_SIZE = 40
MAZE_ROWS = 15
MAZE_COLS = 15
WIDTH = MAZE_COLS * CELL_SIZE
HEIGHT = MAZE_ROWS * CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Generation Visualization")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
BLUE = (0, 120, 255)
GREEN = (0, 200, 0)

maze = [[1 for _ in range(MAZE_COLS)] for _ in range(MAZE_ROWS)]
visited = [[False for _ in range(MAZE_COLS)] for _ in range(MAZE_ROWS)]
stack = []

start_cell = (1, 1)
visited[start_cell[0]][start_cell[1]] = True
maze[start_cell[0]][start_cell[1]] = 0 # bắt đầu đổi ô khai báo đầu tiên từ màu đen -> trắng
stack.append(start_cell) # nhét ô bắt đầu (bước 1 vào stack)


def neighbors(r, c):
    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)] # nhảy 2 bước theo các hướng theo trục tọa độ
    result = []
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 1 <= nr < MAZE_ROWS - 1 and 1 <= nc < MAZE_COLS - 1 and not visited[nr][nc]:
            result.append((nr, nc, dr // 2, dc // 2))
    return result

running = True
generation_complete = False
current = start_cell

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    if not generation_complete:
        nbrs = neighbors(current[0], current[1])
        if nbrs:
            nr, nc, wr, wc = random.choice(nbrs)
            wall_r = current[0] + wr
            wall_c = current[1] + wc # cập nhập vị trí 
            maze[wall_r][wall_c] = 0 # đổi đen thành trắng tạo đường đi
            maze[nr][nc] = 0
            visited[nr][nc] = True #đánh dấu ô được đổi màu ( được tính là đường đi)
            stack.append((nr, nc))# Thêm vào danh sách stack
            current = (nr, nc)
        elif stack:
            current = stack.pop() # Lấy ô gần nhất trong stack (Quay ra tìm đường khác)
        else:
            generation_complete = True
# Set màu cho pygame 
    for row in range(MAZE_ROWS):
        for col in range(MAZE_COLS):
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            color = WHITE if maze[row][col] == 0 else BLACK
            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, GRAY, (x, y, CELL_SIZE, CELL_SIZE), 1)

    if not generation_complete:
        pygame.draw.rect(screen, BLUE, (current[1] * CELL_SIZE, current[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, GREEN, (start_cell[1] * CELL_SIZE, start_cell[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE), 3)

    if generation_complete:
        text_surface = pygame.font.SysFont(None, 30).render('Maze created. Close window when done.', True, (255, 255, 255))
        screen.blit(text_surface, (10, HEIGHT - 30))

    pygame.display.flip()
    clock.tick(15)

pygame.quit()
