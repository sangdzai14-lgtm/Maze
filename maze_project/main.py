"""
Điểm bắt đầu của ứng dụng giải mê cung sử dụng API.
File này xử lý việc nhập liệu, gọi API để lấy mê cung và bắt đầu quá trình mô phỏng.
"""

import sys # Thư viện hệ thống để quản lý tham số và thoát chương trình
from maze import Maze # Nạp lớp Maze để quản lý dữ liệu mê cung
from api_client import fetch_maze_from_api # Nạp hàm gọi API để lấy dữ liệu từ máy chủ
from visualizer import run_visualizer # Nạp trình vẽ đồ họa Pygame
from solver import Solver # Nạp lớp chứa các thuật toán giải mê cung (BFS/DFS)
import pygame 
# Mã API Key cá nhân của bạn để kết nối với dịch vụ APIVerve
API_KEY = "apv_c1493181-d3f7-4c63-a84c-ff8cb326a1f7"

def main() -> None:
    """Chạy quy trình chính của ứng dụng thông qua Terminal."""
    print("=== HỆ THỐNG TẠO MÊ CUNG QUA API ===")

    try:
        # Nhập kích thước từ Terminal (để tránh lỗi treo cửa sổ đồ họa)
        width_str = input("Nhập chiều rộng (ví dụ 31): ").strip()
        height_str = input("Nhập chiều cao (ví dụ 31): ").strip()

        # Nếu không nhập gì, mặc định là 21x21
        if not width_str or not height_str:
            print("Dữ liệu trống. Sử dụng mặc định 21x21.")
            width, height = 21, 21
        else:
            width, height = int(width_str), int(height_str)

        # Lựa chọn thuật toán tìm đường
        algo = input("Chọn thuật toán (BFS, DFS hoặc ASTAR) [Mặc định: BFS]: ").strip().upper()
        if algo not in ["BFS", "DFS", "ASTAR"]:
            algo = "BFS"

        print(f"\nĐang tải mê cung {width}x{height} từ API...")

        # Gọi hàm fetch_maze_from_api để lấy dữ liệu từ máy chủ
        api_data = fetch_maze_from_api(width, height, API_KEY)

        # Khởi tạo đối tượng mê cung và nạp dữ liệu lưới (grid)
        maze = Maze()
        maze.grid = api_data["grid"] # 1 là tường, 0 là đường đi

        # Thiết lập điểm bắt đầu (Start) và điểm kết thúc (End) từ dữ liệu API
        start_raw = api_data["start"]
        end_raw = api_data["end"]
        # Lưu ý: API trả về {x, y} tương ứng với {cột, hàng}
        maze.start = (start_raw["y"], start_raw["x"])
        maze.end = (end_raw["y"], end_raw["x"])

        print(f"Đã lấy xong mê cung. Đang chạy mô phỏng thuật toán {algo}...")

        # Sử dụng lớp Solver để tìm đường giải
        solver = Solver(maze)
        if algo == "DFS":
            # Chạy Tìm kiếm theo chiều sâu
            path, visited_nodes = solver.dfs(maze.grid, maze.start, maze.end)
        elif algo == "ASTAR":
            # Chạy Tìm kiếm A*
            path, visited_nodes = solver.astar(maze.grid, maze.start, maze.end)
        else:
            # Chạy Tìm kiếm theo chiều rộng
            path, visited_nodes = solver.bfs(maze.grid, maze.start, maze.end)

        # Khởi chạy cửa sổ Pygame để vẽ mê cung và animation
        run_visualizer(maze.grid, visited_nodes, path, maze.start, maze.end, algo)

    except Exception as e:
        # Xử lý các lỗi nếu có (lỗi mạng, lỗi nhập liệu, v.v.)
        print(f"\n[LỖI] Không thể chạy chương trình: {str(e)}")
        input("\nNhấn Enter để thoát...")

if __name__ == "__main__":
    main()
