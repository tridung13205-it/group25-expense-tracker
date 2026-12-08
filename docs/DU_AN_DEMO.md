# Mô tả dự án demo — Sổ chi tiêu nhóm

> Tệp này dành cho cả 3 thành viên. Đọc kỹ trước khi nhận việc.

## 1. Mục tiêu

Xây một ứng dụng web nhỏ để quản lý các khoản chi của một nhóm sinh viên:

- Xem danh sách khoản chi.
- Thêm khoản chi mới (nội dung, số tiền, danh mục, người chi).
- Xem tổng chi theo danh mục và theo thành viên.

Dự án **không** nhằm hoàn thiện sản phẩm thương mại. Mục đích chính là tạo lịch sử commit thật của 3 người trong cùng một tuần, có tệp dùng chung, để kiểm chứng hệ thống giám sát hoạt động nhóm.

## 2. Phạm vi

| Có trong phạm vi | Không có trong phạm vi |
|---|---|
| Thành viên: thêm và liệt kê | Đăng nhập, phân quyền |
| Khoản chi: thêm và liệt kê | Sửa/xóa khoản chi |
| Tổng hợp theo danh mục, theo người | Biểu đồ nâng cao, xuất Excel |
| Chạy local bằng Docker hoặc Python | Triển khai Cloud |

## 3. Công nghệ

- Backend: Python 3.11 + FastAPI + SQLite.
- Frontend: HTML, CSS, JavaScript thuần. Không dùng framework, không cần `npm install`.
- Dữ liệu lưu trong tệp `backend/expenses.db` (đã nằm trong `.gitignore`).

## 4. Cấu trúc và quyền sở hữu tệp

| Thư mục / tệp | Người phụ trách |
|---|---|
| `backend/app/**` | Backend (bạn) |
| `backend/tests/**` | Backend (bạn) và Tài liệu/Kiểm thử |
| `frontend/**` | Frontend |
| `README.md`, `docker-compose.yml`, `scripts/**` | Tài liệu/Kiểm thử |
| `docs/api-contract.md` | **Cả 3 người**, mỗi người thêm vào mục riêng |

Không sửa tệp ngoài phạm vi của mình nếu chưa thống nhất trong nhóm.

## 5. Hợp đồng API

Xem `docs/api-contract.md`. Mọi thay đổi API phải cập nhật tệp này **trong cùng commit**.

## 6. Quy ước commit

```
loại(phạm vi): mô tả ngắn

- Dòng giải thích thêm nếu cần.
```

Các `loại` dùng trong dự án: `feat`, `fix`, `docs`, `test`, `chore`.

Ví dụ:

- `feat(api): thêm endpoint tổng hợp chi tiêu`
- `feat(ui): thêm bộ lọc danh mục`
- `docs: cập nhật hợp đồng API cho endpoint tổng hợp`

## 7. Điều kiện hoàn thành (Definition of Done)

Một việc được coi là xong khi:

1. Code chạy được trên máy của người làm.
2. Đã cập nhật tài liệu liên quan.
3. Commit message đúng quy ước.
4. Đã push lên nhánh `main` của repo chung.
5. Không commit `expenses.db`, `.venv`, hay bất kỳ khóa bí mật nào.

## 8. Thời gian

Cả 3 người commit trong **cùng một tuần** (Thứ Hai → Chủ Nhật) để báo cáo tuần của hệ thống giám sát có đủ dữ liệu.

Thứ tự thực hiện:

1. **Backend** khởi tạo repo, push code nền, làm endpoint tổng hợp.
2. **Frontend** clone về, làm giao diện mới.
3. **Tài liệu/Kiểm thử** clone về, hoàn thiện README, Docker và kịch bản kiểm thử.
