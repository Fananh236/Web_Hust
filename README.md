# Shopee Clone

> Dự án học tập xây dựng ứng dụng thương mại điện tử theo mô hình Shopee. Tài liệu này là bản nháp định hướng, không khẳng định các tính năng đã hoàn thành.

## 1. Tổng quan

- **Tên dự án:** Shopee Clone
- **Nhóm:** 3 thành viên
- **Mục tiêu:** Xây dựng hệ thống thương mại điện tử gồm giao diện người dùng, REST API và cơ sở dữ liệu.
- **Trạng thái:** Đang thiết kế và triển khai ban đầu; RDS đã tạo nhưng chưa kết nối Backend.

## 2. Công nghệ

| Thành phần | Công nghệ |
| --- | --- |
| Backend | Python, FastAPI |
| Kiến trúc Backend | Modular Monolith |
| Database | PostgreSQL |
| Database hosting | AWS RDS PostgreSQL |
| Frontend | Vue 3 + TypeScript + Vite |
| UI | Tailwind CSS |
| Routing | Vue Router |
| HTTP client | Axios |
| Frontend state | Pinia |
| ORM và migrations | SQLAlchemy + Alembic |
| Container | Docker / Docker Compose |
| Frontend hosting | AWS S3 + CloudFront |
| Backend hosting | AWS EC2 |

## 3. Kiến trúc dự kiến

```text
Browser --HTTPS--> CloudFront --private origin--> S3 (Vue build)
   |
   +--HTTPS REST API--> FastAPI (Docker Compose / EC2, dự kiến)
                           |--PostgreSQL + TLS--> AWS RDS PostgreSQL
                           +--S3 API--> S3 (ảnh sản phẩm)
```

Frontend chỉ gọi Backend qua API, không kết nối trực tiếp đến database. Database nên được đặt trong mạng riêng, chỉ cho phép Backend truy cập.

## 4. Phạm vi chức năng dự kiến

Các chức năng dưới đây là **đề xuất**, chưa được xác nhận là đã triển khai:

- **Tài khoản:** đăng ký, đăng nhập email/password bằng JWT và đăng nhập Google qua OAuth2/OpenID Connect; xem và cập nhật hồ sơ.
- **Sản phẩm:** xem danh sách, tìm kiếm, lọc, xem chi tiết.
- **Danh mục:** phân loại sản phẩm.
- **Giỏ hàng:** thêm, sửa số lượng, xóa sản phẩm.
- **Đơn hàng:** tạo đơn và xem lịch sử.
- **Vai trò:** Buyer, Seller, Admin. Một Seller có thể sở hữu nhiều Shop và bán ngay sau khi đăng ký, không cần Admin duyệt. Một đơn hàng của Buyer có thể chứa sản phẩm từ nhiều Shop. Admin quản lý User, Shop, Product, Order; khóa tài khoản/gian hàng và xử lý khiếu nại.
- **Thanh toán:** COD (thanh toán khi nhận hàng), chưa tích hợp cổng thanh toán online.

### Quy tắc dữ liệu đa gian hàng 

-  Một Seller có nhiều Shop; một đơn hàng có sản phẩm từ nhiều Shop.
- `users (1) -> (N) shops`, `shops (1) -> (N) products`; `orders (1) -> (N) order_items`, mỗi `order_item` tham chiếu sản phẩm và Shop tại thời điểm đặt hàng.
- Xử lý đơn: Một đơn tổng (`orders`) được chia thành các đơn con theo Shop (`shop_orders`); phí vận chuyển tính riêng từng Shop. Buyer có thể yêu cầu hủy **một đơn con theo Shop**, không bắt buộc hủy toàn bộ đơn tổng. Buyer chỉ được hủy khi Shop **chưa bàn giao hàng cho đơn vị vận chuyển**.
- **Phân quyền:** Seller chỉ quản lý Shop mình sở hữu; Admin có quyền quản trị và xử lý khiếu nại với audit log. Việc khóa Shop/tài khoản cần chặn hành động phù hợp ở Backend.

### Quy tắc checkout và hủy đơn đã chốt

- Buyer checkout một giỏ hàng có sản phẩm từ nhiều Shop thành **một `order` tổng**.
- Backend nhóm `order_items` theo Shop và tạo **một `shop_order` cho mỗi Shop** trong cùng giao dịch database.
- **Phí vận chuyển tính riêng theo Shop**; tổng thanh toán COD dự kiến = tổng tiền sản phẩm + tổng phí vận chuyển của các Shop (trừ giảm giá nếu có).
- Buyer được **hủy theo Shop** bằng cách yêu cầu hủy một `shop_order`; các `shop_order` khác trong cùng `order` không bị hủy theo. Không cho phép hủy riêng từng sản phẩm trong một Shop .
- **Điều kiện hủy đã chốt:** Chỉ cho phép hủy `shop_order` trước khi bàn giao hàng cho đơn vị vận chuyển; sau khi bàn giao, API từ chối yêu cầu hủy. Backend phải kiểm tra trạng thái hiện tại trong transaction để tránh hủy đồng thời với thao tác bàn giao. Cách hoàn tồn kho và cập nhật tổng tiền/COD cần được triển khai nhất quán.

### MVP đề xuất

1. Xem danh sách và chi tiết sản phẩm.
2. Đăng ký/đăng nhập.
3. Thêm sản phẩm vào giỏ hàng.
4. Tạo đơn hàng và xem lịch sử đơn.

## 5. Cấu trúc repository dự kiến

```text
shopee-clone/
├── frontend/                # Vue 3 + TypeScript + Vite
├── backend/                 # FastAPI Modular Monolith
│   └── app/
│       ├── core/          # Cấu hình, DB, bảo mật
│       └── modules/       # auth, users, shops, products, inventory, cart, orders, admin (dự kiến)
├── docker-compose.yml       # Nếu sử dụng Docker Compose
└── README.md
```

Cấu trúc thực tế sẽ được cập nhật khi nhóm thống nhất.

## 6. API dự kiến

| Method | Endpoint | Chức năng |
| --- | --- | --- |
| GET | `/api/products` | Danh sách sản phẩm (phân trang) |
| GET | `/api/products/{id}` | Chi tiết sản phẩm |
| GET | `/api/categories` | Danh mục |
| POST | `/api/auth/register` | Đăng ký |
| POST | `/api/auth/login` | Đăng nhập |
| GET | `/api/users/me` | Hồ sơ người dùng hiện tại |
| GET | `/api/cart` | Xem giỏ hàng |
| POST | `/api/cart/items` | Thêm vào giỏ |
| POST | `/api/orders` | Tạo đơn hàng |
| POST | `/api/shop-orders/{id}/cancel` | Buyer yêu cầu hủy đơn con theo Shop (dự kiến) |

**Lưu ý:** Đây là API contract minh họa, chưa xác nhận endpoint thực tế.

## 7. Cài đặt và chạy dự án

Backend được chia theo domain trong `backend/app/modules/`; ứng dụng FastAPI bắt đầu tại `backend/app/main.py`. Cài dependency backend bằng:

```powershell
python -m pip install -r backend/requirements.txt
```

Các model SQLAlchemy nằm trong `backend/app/modules/*/models.py`; metadata dùng chung được khai báo tại `backend/app/core/database.py`. Có thể chạy API scaffold bằng `uvicorn backend.app.main:app --reload`. Alembic, cấu hình kết nối và migration chưa được thiết lập.

Model giữ nguyên ràng buộc `shops.owner_id UNIQUE` trong DDL, nên hiện mỗi user chỉ có thể sở hữu tối đa một shop; điều này chưa khớp quy tắc Seller sở hữu nhiều Shop ở trên.

> Phiên bản Python/Node.js và hướng dẫn chạy ứng dụng đầy đủ vẫn cần được xác nhận.

Biến môi trường Backend dự kiến:

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@RDS_ENDPOINT:5432/DB_NAME
```

Không commit file `.env`, mật khẩu, token hoặc AWS credentials. Cần cấu hình Security Group, quyền truy cập và TLS phù hợp cho RDS.


## 8.Lưu trữ và triển khai

- **Frontend:** build Vue thành các file tĩnh, lưu trong S3 private bucket và phân phối qua CloudFront với Origin Access Control (OAC). Cần cấu hình SPA fallback cho Vue Router.
- **Ảnh sản phẩm:** lưu trong S3 bucket/prefix riêng; database chỉ lưu object key hoặc URL phù hợp. Cần quy định upload, kiểm tra loại tệp, quyền truy cập và giới hạn dung lượng.
- **Backend:** dự kiến FastAPI chạy trên EC2 bằng Docker Compose; endpoint HTTPS cần cấu hình riêng.
- **Database:** RDS PostgreSQL đã tạo nhưng chưa kết nối; cấu hình mạng private, Security Group và TLS trước khi kết nối.

## 9. Xác nhận vấn đề 

- Frontend: **Vue 3 + TypeScript + Vite + Vue Router + Pinia + Tailwind CSS + Axios**.
- Backend: **FastAPI Modular Monolith**.
- Database: **AWS RDS PostgreSQL** (đã tạo, **chưa kết nối**); dùng **SQLAlchemy + Alembic**.
- Vai trò: **Buyer, Seller, Admin**; Admin quản lý User/Shop/Product/Order, khóa tài khoản/gian hàng và xử lý khiếu nại.
- **Một Seller sở hữu nhiều Shop**; **một Order chứa sản phẩm từ nhiều Shop**.
- **Một đơn tổng + nhiều đơn con theo Shop**; **phí ship tính riêng từng Shop**; **Buyer được hủy từng đơn con theo Shop trước khi bàn giao vận chuyển**.
- Seller có thể **sở hữu nhiều Shop**, tự đăng ký và bán ngay không cần Admin duyệt; thêm sản phẩm, quản lý tồn kho và đơn hàng.
- Một đơn hàng của Buyer có thể chứa sản phẩm từ **nhiều Shop**.
- Admin quản lý **User, Shop, Product, Order**, khóa tài khoản, khóa gian hàng và xử lý khiếu nại.
- Đăng nhập: **email/password + JWT** và **Google OAuth2/OpenID Connect**.
- Thanh toán: **COD**,VnPay/ZaloPay.
- Docker Compose: **local và AWS EC2**.
- Ảnh sản phẩm: **AWS S3**.
- Frontend hosting: **AWS S3 + CloudFront**.

### Luồng xác thực dự kiến

1. Email/password: FastAPI kiểm tra mật khẩu đã hash, cấp access token JWT; refresh token và cơ chế lưu trữ/thu hồi cần chốt.
2. Google: người dùng đăng nhập qua Google OAuth2/OpenID Connect, Backend xác minh danh tính, liên kết hoặc tạo tài khoản nội bộ rồi cấp phiên/token của ứng dụng.
3. Backend kiểm tra quyền theo vai trò trên từng endpoint; không tin vai trò do Frontend gửi lên.

