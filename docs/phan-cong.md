# Phân công công việc

## Tổng quan

| Thành viên | Vai trò | Phạm vi chính | Commit dự kiến |
|---|---|---|---|
| Bạn | Backend / API | `backend/app/**`, `backend/tests/**` | 2 commit |
| Lê Quốc Tính | Frontend | `frontend/**` | 1 commit |
| Hoàng Phước Minh | Tài liệu / Kiểm thử | `README.md`, `docker-compose.yml`, `scripts/**` | 1 commit |

## 1. Backend — Nguyễn Võ Trí Dũng

**Việc 1 — Khởi tạo repo và code nền**

- Tạo repo GitHub công khai, push toàn bộ code nền hiện có.
- Commit: `chore: khởi tạo skeleton API và giao diện`.

**Việc 2 — API tổng hợp chi tiêu**

- Thêm `GET /api/expenses/summary` trả về:
  - `total`: tổng số tiền.
  - `count`: số khoản chi.
  - `by_category`: danh sách `{category, total, count}`.
  - `by_member`: danh sách `{member_id, member_name, total, count}`.
- Viết test cho endpoint mới.
- Cập nhật mục **4** trong `docs/api-contract.md`.
- Cập nhật mục **API** trong `README.md`.
- Commit: `feat(api): thêm endpoint tổng hợp chi tiêu`.

**Điều kiện xong:** `python -m pytest -q` chạy qua toàn bộ test.

## 2. Frontend — Lê Quốc Tính

- Thêm bộ lọc theo danh mục cho bảng khoản chi.
- Thêm khu vực thẻ tổng hợp: tổng tiền, số khoản chi, tổng theo danh mục.
- Gọi `GET /api/expenses/summary` và `GET /api/expenses?category=...`.
- Cập nhật mục **5** trong `docs/api-contract.md` (ghi chú trường dữ liệu giao diện dùng).
- Commit: `feat(ui): thêm thẻ tổng hợp và bộ lọc danh mục`.

**Điều kiện xong:** mở trang, thêm khoản chi, thấy bảng và thẻ tổng hợp cập nhật đúng.

## 3. Tài liệu / Kiểm thử — Hoàng Phước Minh

- Hoàn thiện `README.md`: thành viên, cách chạy, cách kiểm thử, cấu trúc.
- Bổ sung `healthcheck` cho `docker-compose.yml`.
- Viết `scripts/smoke_test.py` kiểm tra nhanh API bằng Python chuẩn.
- Cập nhật mục **6** trong `docs/api-contract.md` (cách kiểm thử).
- Commit: `docs: hoàn thiện README, docker-compose và smoke test`.

**Điều kiện xong:** chạy `python scripts/smoke_test.py` khi API đang chạy, nhận `PASS`.

## Tệp dùng chung

`docs/api-contract.md` là tệp **cả 3 người cùng sửa**, mỗi người chỉ thêm vào mục được giao. Đây là bằng chứng để hệ thống giám sát hiển thị cạnh nối giữa các thành viên.
