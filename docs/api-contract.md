# Hợp đồng API — Sổ chi tiêu nhóm

Base URL local: `http://localhost:8000`

Mọi phản hồi là JSON. Lỗi có dạng `{"detail": "mô tả"}`.

## 1. Hệ thống

| Method | Path | Mô tả | Body | Phản hồi |
|---|---|---|---|---|
| GET | `/health` | Kiểm tra API còn sống | — | `{"status": "ok"}` |

## 2. Thành viên

| Method | Path | Mô tả | Body | Phản hồi |
|---|---|---|---|---|
| GET | `/api/members` | Danh sách thành viên | — | `[{id, name, role}]` |
| POST | `/api/members` | Thêm thành viên | `{name, role?}` | `201 {id, name, role}` |

## 3. Khoản chi

| Method | Path | Mô tả | Body | Phản hồi |
|---|---|---|---|---|
| GET | `/api/expenses` | Danh sách khoản chi, lọc được theo danh mục | — | `[{id, title, amount, category, member_id, member_name, created_at}]` |
| GET | `/api/expenses?category=Ăn uống` | Danh sách theo danh mục | — | như trên |
| POST | `/api/expenses` | Thêm khoản chi | `{title, amount, category?, member_id}` | `201 {id, title, amount, category, member_id, member_name, created_at}` |

Mã lỗi:

- `404`: không tìm thấy thành viên.
- `422`: dữ liệu không hợp lệ (ví dụ `amount <= 0`).

## 4. Tổng hợp

_Chưa triển khai._ Backend sẽ bổ sung `GET /api/expenses/summary` tại đây.

## 5. Ghi chú giao diện

_Chưa cập nhật._ Frontend sẽ ghi các trường dữ liệu đang dùng tại đây.

## 6. Kiểm thử

_Chưa cập nhật._ Tài liệu/Kiểm thử sẽ ghi cách chạy kiểm thử tại đây.
