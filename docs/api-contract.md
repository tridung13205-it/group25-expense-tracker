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
| DELETE | `/api/members/{id}` | Xóa thành viên (kèm các khoản chi của họ) | — | `204`, hoặc `404` nếu không có |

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

| Method | Path | Mô tả | Body | Phản hồi |
|---|---|---|---|---|
| GET | `/api/expenses/summary` | Tổng hợp toàn bộ khoản chi | — | `{total, count, by_category, by_member}` |

Trong đó:

- `total`: tổng số tiền của tất cả khoản chi.
- `count`: tổng số khoản chi.
- `by_category`: mảng `{category, total, count}`, sắp xếp giảm dần theo `total`.
- `by_member`: mảng `{member_id, member_name, total, count}`, sắp xếp giảm dần theo `total`.

Ví dụ:

```json
{
  "total": 70000,
  "count": 2,
  "by_category": [
    {"category": "Ăn uống", "total": 50000, "count": 1},
    {"category": "Di chuyển", "total": 20000, "count": 1}
  ],
  "by_member": [
    {"member_id": 1, "member_name": "An", "total": 70000, "count": 2}
  ]
}
```

Khi chưa có khoản chi: `total = 0`, `count = 0`, hai mảng rỗng.

## 5. Ghi chú giao diện

Trang `frontend/index.html` gọi các endpoint sau qua `frontend/app.js` (base URL mặc định `http://localhost:8000`):

- `GET /api/members` — tải danh sách thành viên.
- `POST /api/members` — thêm thành viên.
- `DELETE /api/members/{id}` — xóa thành viên; các khoản chi tương ứng cũng bị xóa theo.
- `GET /api/expenses` — tải bảng khoản chi.
- `GET /api/expenses?category=<tên danh mục>` — tải bảng theo bộ lọc; giá trị danh mục được URL-encode.
- `POST /api/expenses` — thêm khoản chi.
- `GET /api/expenses/summary` — tải khu vực thẻ tổng hợp.

Các trường dữ liệu đang dùng:

- Khoản chi: `title`, `amount`, `category`, `member_name` (và `member_id` khi gửi `POST`).
- Thành viên: `id`, `name` (và `role` khi hiển thị danh sách).
- Tổng hợp: `total`, `count`, `by_category` với từng phần tử `{category, total, count}`.

Cách xử lý khi chưa có dữ liệu hoặc API lỗi:

- Khi `total = 0`, `count = 0`, `by_category` rỗng: thẻ Tổng chi hiện `0 ₫`, Số khoản chi hiện `0`, Danh mục nhiều nhất hiện `—`, danh sách tổng theo danh mục hiện "Chưa có dữ liệu.".
- Khi API lỗi, trang hiển thị thông báo lỗi ở khu vực trạng thái và giữ nguyên giao diện, không làm vỡ trang.
- Bộ lọc danh mục gồm "Tất cả" và các danh mục hiện có trong `by_category`; sau khi thêm khoản chi, bảng và thẻ tổng hợp được tải lại.

## 6. Kiểm thử

_Chưa cập nhật._ Tài liệu/Kiểm thử sẽ ghi cách chạy kiểm thử tại đây.
