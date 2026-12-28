# Frontend Shopee Clone

Frontend dùng Vue 3, TypeScript, Vite, Vue Router, Pinia, Tailwind CSS và Axios. Trong [issue #5](https://github.com/Fananh236/Web_Hust/issues/5), các trang chỉ là trang tạm để kiểm tra định tuyến.

## 1. Cài đặt và chạy

Dùng Node.js 22.12 trở lên (bản 22 LTS hoặc 24 LTS). Các lệnh bên dưới bắt đầu ở thư mục gốc của repo.

### Windows PowerShell

```powershell
Set-Location frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

### Linux và macOS

```bash
cd frontend
npm ci
cp .env.example .env
npm run dev
```

Mở <http://localhost:5173>. Dùng đúng `localhost` và cổng 5173 vì CORS mặc định của backend chỉ cho phép địa chỉ này. Nếu cổng đang bận, Vite sẽ báo lỗi thay vì chuyển sang cổng khác.

`npm ci` cài đúng phiên bản trong `package-lock.json`. Với Node 22 cũ hơn 22.22, npm có thể in cảnh báo `EBADENGINE`, có thể bỏ qua. Chỉ dùng `npm install <gói>` khi cần thêm thư viện, rồi commit cả `package.json` và `package-lock.json`.

## 2. Các lệnh

| Lệnh | Tác dụng |
| --- | --- |
| `npm run dev` | Chạy server phát triển |
| `npm run type-check` | Kiểm tra kiểu TypeScript, gồm cả file `.vue` |
| `npm run test` | Chạy test một lần |
| `npm run test:watch` | Chạy lại test khi sửa file |
| `npm run build` | Kiểm tra kiểu rồi build vào `dist/` |
| `npm run preview` | Xem thử bản build |

## 3. Cấu hình

| Biến | Ví dụ | Ý nghĩa |
| --- | --- | --- |
| `VITE_API_BASE_URL` | `http://localhost:8000/api/v1` | Địa chỉ gốc của API, bắt buộc |

Khởi động lại Vite sau khi sửa `.env`. Giá trị được ghi vào bundle lúc build, vì vậy cần đặt địa chỉ API production trước khi chạy `npm run build`. Mọi biến `VITE_*` đều công khai với người dùng, không đặt mật khẩu hay khóa bí mật vào đó.

## 4. Cấu trúc

```text
frontend/
├── public/              # File tĩnh, giữ nguyên khi build
├── src/
│   ├── assets/          # Ảnh, font được import trong mã nguồn
│   ├── components/      # common dùng chung; buyer, seller, admin theo vai trò
│   ├── layouts/         # Khung trang MainLayout, SellerLayout, AdminLayout
│   ├── views/           # Mỗi file là một trang gắn với route
│   ├── router/          # Khai báo route
│   ├── stores/          # Pinia store
│   ├── services/        # Axios client và các hàm gọi API
│   ├── types/           # Kiểu TypeScript dùng chung
│   └── style.css        # Tailwind và màu của giao diện
└── tests/
```

| Đường dẫn | Trang | Layout |
| --- | --- | --- |
| `/` | Trang chủ | `MainLayout` |
| `/login` | Đăng nhập | `MainLayout` |
| `/register` | Đăng ký | `MainLayout` |
| `/cart` | Giỏ hàng | `MainLayout` |
| `/seller` | Tổng quan gian hàng | `SellerLayout` |
| `/admin` | Tổng quan hệ thống | `AdminLayout` |
| Đường dẫn khác | Không tìm thấy trang | `MainLayout` |

Dùng alias `@/` thay cho `src/`, ví dụ `import { api } from '@/services/api'`. Không đặt tên thư mục là `lib` hoặc `build` vì `.gitignore` ở gốc repo đang bỏ qua các tên này.

## 5. Gọi API

Luôn gọi qua `api` trong [src/services/api.ts](src/services/api.ts) và dùng đường dẫn sau `/api/v1`. Phản hồi lỗi `{"error": {"code", "message"}}` của backend được chuyển thành `ApiError`.

```ts
import { api, ApiError } from '@/services/api'

try {
  const { data } = await api.get('/products/ping')
} catch (error) {
  if (error instanceof ApiError) console.log(error.code, error.status)
}
```

Khi không có phản hồi hợp lệ, `code` là `HTTP_ERROR`, `TIMEOUT` hoặc `NETWORK_ERROR`.

Các route `/seller` và `/admin` chưa chặn truy cập. Đăng nhập, lưu token và phân quyền sẽ được làm ở issue riêng. Kiểu `User` trong [src/types/user.ts](src/types/user.ts) là tạm thời cho đến khi chốt API contract ở [#6](https://github.com/Fananh236/Web_Hust/issues/6).
