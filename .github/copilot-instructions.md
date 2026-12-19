# Hướng dẫn AI cho Shopee Clone

- Đọc `README.md` và kiểm tra cấu trúc, mã nguồn, dependency hiện có trước khi sửa. README mô tả định hướng; không suy ra tính năng đã hoàn thành nếu chưa thấy trong code.
- Chọn skill trong `.github/skills/` phù hợp với yêu cầu; chỉ nạp các skill liên quan.
- Giữ kiến trúc dự kiến: Vue 3 + TypeScript ở frontend; FastAPI modular monolith ở backend; PostgreSQL qua SQLAlchemy/Alembic. Không tạo cấu trúc giả định nếu repository chưa có.
- Quy tắc nghiệp vụ cốt lõi: Seller có nhiều Shop; một Order có thể gồm nhiều Shop; mỗi Shop có một `shop_order`; hủy theo `shop_order` chỉ trước khi bàn giao vận chuyển và phải kiểm tra trạng thái nguyên tử cùng cập nhật tồn kho/tổng tiền.
- Bảo mật và phân quyền phải được thực thi ở backend. Không tin role/id do client gửi, không đưa secrets vào code, không kết nối frontend trực tiếp tới database.
- Khi README có thông tin chưa thống nhất hoặc chưa quyết định, không âm thầm chọn một phương án; nêu rõ hoặc hỏi người dùng trước khi triển khai hành vi có ảnh hưởng.
- Thay đổi nhỏ, theo conventions hiện có; thêm/cập nhật test cho hành vi thay đổi và chạy lệnh kiểm tra phù hợp với repository thực tế.
- Trả lời ngắn gọn bằng tiếng Việt, ghi rõ file đã đổi và kết quả kiểm tra.
