# Giải thích các thư viện sử dụng trong dự án Maze

Dưới đây là danh sách và chức năng của các thư viện (cả thư viện chuẩn của Python và thư viện cài thêm) được sử dụng trong mã nguồn:

## 1. pygame (Thư viện cài thêm)
- **Chức năng:** Đây là thư viện chính dùng để xây dựng giao diện đồ họa.
- **Tại sao sử dụng?** 
    - Dùng để tạo cửa sổ ứng dụng.
    - Vẽ các đường kẻ (tường), hình vuông (điểm bắt đầu), hình tròn (điểm kết thúc).
    - Quản lý hoạt ảnh (animation) để người dùng thấy thuật toán đang chạy từng bước.
    - Xử lý các sự kiện như khi bạn bấm nút đóng cửa sổ (X).

## 2. requests (Thư viện cài thêm)
- **Chức năng:** Dùng để gửi các yêu cầu HTTP tới máy chủ trên Internet.
- **Tại sao sử dụng?** 
    - Dùng để kết nối với API của `apiverve.com`.
    - Gửi kích thước mê cung lên máy chủ và nhận về dữ liệu cấu trúc mê cung dưới dạng JSON.

## 3. collections.deque (Thư viện chuẩn của Python)
- **Chức năng:** Cung cấp cấu trúc dữ liệu "Hàng đợi" (Queue) hai đầu.
- **Tại sao sử dụng?** 
    - Rất quan trọng cho thuật toán **BFS (Breadth-First Search)**.
    - Giúp lấy phần tử cũ nhất ra (FIFO - First In First Out) với tốc độ cực nhanh, giúp thuật toán tìm đường ngắn nhất hiệu quả.

## 4. tkinter (Thư viện chuẩn của Python)
- **Chức năng:** Thư viện tạo giao diện người dùng (GUI) cơ bản của Python.
- **Tại sao sử dụng?** 
    - Dùng để hiển thị các hộp thoại thông báo lỗi (Messagebox) khi có sự cố xảy ra (ví dụ: lỗi mạng hoặc sai API Key).

## 5. sys (Thư viện chuẩn của Python)
- **Chức năng:** Cung cấp các biến và hàm tương tác trực tiếp với hệ điều hành/trình thông dịch Python.
- **Tại sao sử dụng?** 
    - Giúp quản lý các tham số hệ thống và thoát chương trình một cách sạch sẽ.

## 6. typing (Thư viện chuẩn của Python)
- **Chức năng:** Hỗ trợ "Type Hinting" (gợi ý kiểu dữ liệu).
- **Tại sao sử dụng?** 
    - Giúp người viết code (và VS Code) hiểu rõ một hàm cần nhận vào cái gì (ví dụ: `List`, `Tuple`, `Dict`) và trả về cái gì. Điều này giúp code ít lỗi và dễ đọc hơn.

---
**Lưu ý:** Để chạy được dự án, bạn cần cài đặt 2 thư viện chính là `pygame` và `requests` bằng lệnh:
`pip install pygame requests`
