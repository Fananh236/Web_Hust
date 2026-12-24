# Backend Shopee Clone

Backend chạy bằng một ứng dụng FastAPI. Mỗi nhóm chức năng có router riêng. Trong [issue #4](https://github.com/Fananh236/Web_Hust/issues/4), các router chỉ trả kết quả kiểm tra. Bạn có thể chạy trên máy cá nhân mà chưa cần PostgreSQL, Docker, tài khoản AWS hay khóa JWT.

## 1. Cài đặt và chạy

Dùng Python 3.10 trở lên. Các lệnh bên dưới bắt đầu ở thư mục gốc của repo. Chạy lệnh tạo môi trường và cài đặt một lần. Sau đó chỉ cần chạy lại lệnh Uvicorn từ thư mục `backend/`.

### Windows PowerShell

```powershell
Set-Location backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Gọi trực tiếp Python trong `.venv` để dùng đúng môi trường mà không cần chạy script kích hoạt.

### Linux và macOS

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python -m uvicorn app.main:app --reload
```

Tùy chọn `-e` cho phép sửa mã nguồn mà không cần cài lại gói. Nhóm `[test]` bổ sung pytest và các thư viện cho TestClient. Để chỉ chạy API, dùng `python -m pip install -e .` với Python trong môi trường ảo.

## 2. Thử một request

1. Mở [GET /health](http://127.0.0.1:8000/health). Kết quả mong đợi là HTTP 200 và `{"status":"ok"}`. Đường dẫn này kiểm tra ứng dụng đang trả lời, độc lập với phiên bản API và database.
2. Mở [Swagger UI](http://127.0.0.1:8000/docs). Chọn `GET /api/v1/products/ping`, bấm **Try it out**, rồi **Execute**. Kết quả là `{"module":"products","status":"ok"}`.
3. Kiểm tra danh sách route tại [OpenAPI JSON](http://127.0.0.1:8000/openapi.json). Nhấn Ctrl+C tại terminal để tắt server.

## 3. Đọc mã theo đường đi của request

Với `GET /api/v1/products/ping`, hãy đọc theo thứ tự sau.

1. [app/main.py](app/main.py) tạo ứng dụng, gắn middleware, xử lý lỗi và đăng ký router chung. Trong `lifespan`, phần trước `yield` chạy khi khởi động. Phần `finally` chạy khi ứng dụng dừng.
2. [app/api/router.py](app/api/router.py) gắn tiền tố `/api/v1` cho các router thành phần. Chỉ khai báo phiên bản tại đây.
3. [app/modules/products/router.py](app/modules/products/router.py) ghép `/products` với `/ping`, rồi trả kết quả. Các module cùng chạy trong một tiến trình khi khởi động bằng lệnh trên.

| Thư mục trong `app/modules/` | Phạm vi dự kiến | Đường dẫn thử sau `/api/v1` |
| --- | --- | --- |
| `auth` | Xác thực tài khoản | `/auth/ping` |
| `users` | Hồ sơ người dùng | `/users/ping` |
| `shops` | Gian hàng của Seller | `/shops/ping` |
| `products` | Sản phẩm của Shop | `/products/ping` |
| `categories` | Danh mục sản phẩm | `/categories/ping` |
| `carts` | Giỏ hàng của Buyer | `/cart/ping` |
| `orders` | Đơn tổng và đơn con theo Shop | `/orders/ping` |
| `admin` | Quản trị hệ thống | `/admin/ping` |

Giữ tên thư mục `carts` theo #4 và URL số ít `/cart` theo ví dụ [#6](https://github.com/Fananh236/Web_Hust/issues/6). Các route thử công khai chỉ xác nhận việc đăng ký router. Chức năng nghiệp vụ và phân quyền sẽ được triển khai riêng.

Khi mở rộng, giữ xử lý nghiệp vụ trong module phụ trách. Tránh import router của module khác. Đặt cấu hình và tiện ích dùng chung trong `app/core/`, các dependency FastAPI dùng chung trong `app/dependencies/`.

## 4. Cấu hình

Mặc định ứng dụng chạy được khi chưa có `.env`. Nếu cần tùy chỉnh, sao chép [mẫu](.env.example) thành `backend/.env` rồi sửa giá trị và khởi động lại. Biến môi trường của tiến trình được ưu tiên hơn file. Không commit `.env` hay thông tin đăng nhập.

| Biến | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `APP_NAME` | `Shopee Clone API` | Tên ứng dụng trên Swagger |
| `APP_ENV` | `development` | Chọn `development`, `test` hoặc `production` |
| `LOG_LEVEL` | `INFO` | Mức log của mã trong `app` |
| `CORS_ORIGINS` | Chỉ cho phép `http://localhost:5173` ở development | Danh sách JSON các origin chính xác. Ở test và production mặc định là danh sách trống |
| `DATABASE_URL` | Không đặt | Dành cho #7 và #8. Ứng dụng chưa mở kết nối |

Nếu Vue chạy từ `http://127.0.0.1:5173`, thêm giá trị này vào `CORS_ORIGINS`. Trình duyệt coi `localhost` và `127.0.0.1` là hai host khác nhau.

```dotenv
CORS_ORIGINS=["http://localhost:5173","http://127.0.0.1:5173"]
```

Khi triển khai, đặt `APP_ENV=production` và chỉ liệt kê origin thực tế của frontend. Không thêm đường dẫn API hoặc ký tự `*` vào origin. Phía Vue có thể đặt `VITE_API_BASE_URL=http://localhost:8000/api/v1` khi phát triển.

## 5. Chạy test

Trong thư mục `backend/`, dùng một trong hai lệnh sau. TestClient tự chạy vòng đời ứng dụng, nên có thể tắt Uvicorn trước khi chạy test.

```powershell
# Windows PowerShell
.\.venv\Scripts\python.exe -m pytest -q
```

```bash
# Linux và macOS sau khi kích hoạt .venv
python -m pytest -q
```

- [test_health.py](tests/test_health.py) kiểm tra tình trạng ứng dụng khi thiếu token và DB.
- [test_core.py](tests/test_core.py) kiểm tra cấu hình, startup, shutdown, CORS và phản hồi lỗi.
- [test_routes.py](tests/test_routes.py) kiểm tra từng router, tiền tố phiên bản, Swagger và OpenAPI.
