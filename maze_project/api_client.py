import requests # Thư viện gửi yêu cầu HTTP để lấy dữ liệu từ API trên Internet

def fetch_maze_from_api(width: int, height: int, api_key: str):
    """
    Kết nối và lấy dữ liệu mê cung từ dịch vụ APIVerve.
    Trả về đối tượng 'data' chứa lưới (grid), điểm đầu và điểm cuối.
    """
    # Đường dẫn URL của API
    url = "https://api.apiverve.com/v1/maze"

    # Các tham số gửi đi (kích thước mê cung)
    params = {
        "width": width,
        "height": height
    }

    # Header chứa khóa API để xác thực tài khoản
    headers = {
        "x-api-key": api_key
    }

    try:
        # Thực hiện yêu cầu GET tới máy chủ API
        response = requests.get(url, params=params, headers=headers)

        # Kiểm tra nếu có lỗi HTTP (như 403, 404, 500)
        response.raise_for_status()

        # Chuyển đổi dữ liệu nhận được sang định dạng JSON (Python dict)
        json_data = response.json()

        # Nếu trạng thái API báo thành công (ok), trả về phần dữ liệu mê cung
        if json_data.get("status") == "ok":
            return json_data["data"]
        else:
            # Nếu API báo lỗi từ phía máy chủ
            raise Exception(f"Lỗi API: {json_data.get('error', 'Lỗi không xác định')}")

    except requests.exceptions.RequestException as e:
        # Xử lý lỗi kết nối mạng
        raise Exception(f"Lỗi mạng: {str(e)}")
