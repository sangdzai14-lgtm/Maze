# Báo cáo: Cập nhật Giao diện Dark-Mode và Thuật toán DFS

Tôi đã thực hiện các cập nhật quan trọng để Maze không chỉ trông đẹp hơn mà còn đầy đủ tính năng thuật toán theo yêu cầu của bạn.

## 1. Giao diện Dark-Mode (Black & Dark Grey)
- **Nền & Đường đi:** Chuyển sang màu xám đen cực tối `(30, 30, 30)`.
- **Tường (Walls):** Thay vì vẽ khối đặc, tôi sử dụng các đường kẻ xám nhạt `(60, 60, 60)` để tạo hiệu ứng "thin line maze" chuyên nghiệp như ảnh mẫu.
- **Đường giải (Solution Path):** Hiển thị bằng màu trắng nổi bật trên nền tối.

## 2. Kích hoạt Thuật toán DFS
- **Tại sao DFS không chạy trước đó?** Trong phiên bản cũ, code chỉ được thiết lập để gọi BFS và bỏ qua bước hoạt ảnh (animation) để hiển thị mê cung tĩnh.
- **Cập nhật mới:**
    - Tôi đã viết thêm hàm `dfs()` vào class `Solver`.
    - Khi bạn bấm Run, chương trình sẽ hỏi bạn muốn chạy **BFS** hay **DFS**.
    - **Hoạt ảnh (Animation):** Cả BFS và DFS hiện đều có animation mô phỏng quá trình tìm kiếm (các ô sẽ sáng lên khi thuật toán đi qua) trước khi hiện đường giải cuối cùng.

## 3. Tối ưu hóa trải nghiệm
- **Nhập liệu:** Hộp thoại yêu cầu nhập Width, Height và lựa chọn Algorithm (BFS/DFS).
- **Căn chỉnh:** Mê cung tự động co giãn để hiển thị tốt nhất trên màn hình tối đa 1200x900.

---
**Cách kiểm tra:**
1. Chạy `python maze_project/main.py`.
2. Nhập kích thước (ví dụ: 41 41).
3. Nhập **DFS** vào hộp thoại thuật toán.
4. Quan sát quá trình DFS tìm kiếm trên nền tối và hiện đường giải màu trắng.
