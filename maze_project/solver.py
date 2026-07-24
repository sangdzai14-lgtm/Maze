"""
Module Solver: Chứa các thuật toán tìm đường giải mê cung.
Bao gồm BFS (Tìm kiếm theo chiều rộng) và DFS (Tìm kiếm theo chiều sâu).
"""

from __future__ import annotations # Hỗ trợ gợi ý kiểu dữ liệu (Type Hinting) cho các phiên bản Python cũ
import heapq # Thư viện hàng đợi ưu tiên cho thuật toán A*
from collections import deque # Thư viện cung cấp cấu trúc hàng đợi (Queue) tốc độ cao cho BFS
from typing import Deque, Dict, List, Tuple # Các kiểu dữ liệu gợi ý để code rõ ràng hơn
from maze import Maze # Nạp lớp Maze để biết cấu trúc dữ liệu cần giải

# Định nghĩa các kiểu dữ liệu cho dễ quản lý
MazeGrid = list[list[int | str]]
Position = tuple[int, int]

def reconstruct_path(
    parent: Dict[Position, Position],
    start: Position,
    end: Position,
) -> List[Position]:
    """
    Hàm truy vết ngược để tìm đường đi từ điểm Kết thúc về điểm Bắt đầu.
    Sử dụng bảng 'parent' lưu trữ nguồn gốc của mỗi ô được duyệt qua.
    """
    if end == start:
        return [start]

    if end not in parent:
        return []

    path: List[Position] = [end]
    current = end

    # Duyệt ngược từ điểm kết thúc về điểm bắt đầu qua các nút cha
    while current != start:
        if current not in parent:
            return []
        current = parent[current]
        path.append(current)

    # Đảo ngược danh sách để có đường đi từ Start -> End
    path.reverse()
    return path


class Solver:
    """Lớp chứa logic giải mê cung."""

    def __init__(self, maze: Maze) -> None:
        """Khởi tạo Solver với dữ liệu của mê cung."""
        self.maze = maze

    def dfs(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> tuple[List[Position], List[Position]]:
        """
        Thuật toán Tìm kiếm theo chiều sâu (DFS).
        Sử dụng cấu trúc Stack (LIFO) - ô nào vào sau cùng sẽ được lấy ra trước.
        DFS thường đi sâu nhất có thể trước khi quay lui, không đảm bảo đường đi ngắn nhất.
        """
        stack: List[Position] = [start] # Ngăn xếp chứa các ô chuẩn bị duyệt
        visited: set[Position] = {start} # Tập hợp các ô đã ghé thăm
        visited_nodes: List[Position] = [] # Thứ tự các ô được duyệt để làm animation
        parent: Dict[Position, Position] = {} # Lưu vết đường đi

        while stack:
            current = stack.pop() # Lấy ô mới nhất ra khỏi stack
            visited_nodes.append(current)

            # Nếu đã tới đích thì dừng
            if current == end:
                break

            # Duyệt các ô hàng xóm (trên, dưới, trái, phải)
            for neighbor in self._get_neighbors(current, maze):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    stack.append(neighbor) # Thêm hàng xóm vào stack để duyệt tiếp

        # Tái tạo đường đi từ bảng parent
        path = reconstruct_path(parent, start, end)
        return path, visited_nodes

    def astar(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> tuple[List[Position], List[Position]]:
        """
        Thuật toán A* (A-star).
        Sử dụng hàm ước lượng (Heuristic) để ưu tiên duyệt các ô có khả năng gần đích hơn.
        Đây là thuật toán tìm đường thông minh và tối ưu nhất.
        """
        def heuristic(a: Position, b: Position) -> int:
            # Sử dụng khoảng cách Manhattan làm hàm ước lượng
            return abs(a[0] - b[0]) + abs(a[1] - b[1])

        # Hàng đợi ưu tiên lưu trữ (priority, position)
        open_list: List[tuple[int, Position]] = [(0, start)]
        visited_nodes: List[Position] = []
        parent: Dict[Position, Position] = {}
        g_score: Dict[Position, int] = {start: 0}

        while open_list:
            _, current = heapq.heappop(open_list)

            if current in visited_nodes:
                continue

            visited_nodes.append(current)

            if current == end:
                break

            for neighbor in self._get_neighbors(current, maze):
                tentative_g_score = g_score[current] + 1
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    g_score[neighbor] = tentative_g_score
                    f_score = tentative_g_score + heuristic(neighbor, end)
                    parent[neighbor] = current
                    heapq.heappush(open_list, (f_score, neighbor))

        path = reconstruct_path(parent, start, end)
        return path, visited_nodes

    def bfs(
        self,
        maze: MazeGrid,
        start: Position,
        end: Position,
    ) -> tuple[List[Position], List[Position]]:
        """
        Thuật toán Tìm kiếm theo chiều rộng (BFS).
        Sử dụng cấu trúc Queue (FIFO) - ô nào vào trước sẽ được lấy ra trước.
        BFS đảm bảo tìm thấy đường đi ngắn nhất trong mê cung không có trọng số.
        """
        queue: Deque[Position] = deque([start]) # Hàng đợi chứa các ô chuẩn bị duyệt
        visited: set[Position] = {start}
        visited_nodes: List[Position] = []
        parent: Dict[Position, Position] = {}

        while queue:
            current = queue.popleft() # Lấy ô cũ nhất ra khỏi hàng đợi
            visited_nodes.append(current)

            if current == end:
                break

            for neighbor in self._get_neighbors(current, maze):
                if neighbor in visited:
                    continue

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor) # Thêm hàng xóm vào hàng đợi

        path = reconstruct_path(parent, start, end)
        return path, visited_nodes

    def _get_neighbors(
        self,
        position: Position,
        maze: MazeGrid,
    ) -> List[Position]:
        """Lấy danh sách các ô hàng xóm hợp lệ (không phải tường và nằm trong biên)."""
        row, col = position
        neighbors: List[Position] = []
        # Các bước di chuyển: Lên, Xuống, Trái, Phải
        candidate_steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for d_row, d_col in candidate_steps:
            next_row = row + d_row
            next_col = col + d_col

            # Kiểm tra xem ô tiếp theo có nằm trong mê cung không
            if not self._is_inside_maze(next_row, next_col, maze):
                continue

            # Kiểm tra xem ô tiếp theo có phải là đường đi (0) không
            if not self._is_walkable(maze[next_row][next_col]):
                continue

            neighbors.append((next_row, next_col))

        return neighbors

    def _is_inside_maze(self, row: int, col: int, maze: MazeGrid) -> bool:
        """Kiểm tra tọa độ có nằm trong giới hạn của lưới không."""
        return 0 <= row < len(maze) and 0 <= col < len(maze[0])

    def _is_walkable(self, value: int | str) -> bool:
        """Kiểm tra xem ô đó có thể đi qua được không (khác 1)."""
        return str(value) != "1"
