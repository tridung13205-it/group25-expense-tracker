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

_Chưa cập nhật._ Frontend sẽ ghi các trường dữ liệu đang dùng tại đây.

## 6. Kiểm thử

_Chưa cập nhật._ Tài liệu/Kiểm thử sẽ ghi cách chạy kiểm thử tại đây.
