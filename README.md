# Sổ chi tiêu nhóm — Group Expense Tracker

Repo demo cho đồ án **Giám sát hoạt động nhóm sinh viên trên GitHub** (Nhóm 25, Trường Đại học Thủ Dầu Một).

Mục đích của repo: tạo ra lịch sử commit thật của 3 thành viên trong cùng một tuần, có tệp được nhiều người cùng sửa, để đem về chạy thử hệ thống giám sát.

## Thành viên

| Vai trò | Họ tên | GitHub |
|---|---|---|
| Backend / API (trưởng nhóm) | Nguyễn Võ Trí Dũng | `@tridung13205-it` |
| Frontend | Lê Quốc Tính | `@TinhLe247` |
| Tài liệu / Kiểm thử | Hoàng Phước Minh | `@Minh976` |

## Công nghệ

- **Backend:** Python 3.11, FastAPI, SQLite
- **Frontend:** HTML + CSS + JavaScript thuần, không cần bước build
- **Chạy chung:** Docker Compose

## Chạy nhanh

### Cách 1 — Docker Compose

```bash
docker compose up
```

- Giao diện: <http://localhost:5173>
- API + Swagger: <http://localhost:8000/docs>

### Cách 2 — Chạy trực tiếp

```bash
# Terminal 1: API
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload

# Terminal 2: giao diện
cd frontend
python -m http.server 5173
```

## Cấu trúc

```
backend/
  app/
    main.py            # khởi tạo FastAPI, CORS, health
    database.py        # kết nối SQLite, tạo bảng
    schemas.py         # kiểu dữ liệu đầu vào
    routers/
      members.py       # API thành viên
      expenses.py      # API khoản chi
  tests/               # kiểm thử API
frontend/
  index.html           # giao diện một trang
  styles.css
  app.js               # gọi API và hiển thị
scripts/
  smoke_test.py        # kiểm tra nhanh API bằng thư viện chuẩn
docs/
  DU_AN_DEMO.md        # mô tả dự án
  phan-cong.md         # phân công
  api-contract.md      # hợp đồng API dùng chung
```

## Kiểm thử

### Kiểm thử tự động (pytest)

```bash
cd backend
python -m pytest -q
```

Bộ test dùng cơ sở dữ liệu tạm (xem `backend/conftest.py`) nên không ảnh hưởng tới `expenses.db` thật.

### Smoke test API (khi API đang chạy)

Khởi động API trước (`uvicorn app.main:app --port 8000` hoặc `docker compose up`), sau đó ở thư mục gốc repo chạy:

```bash
python scripts/smoke_test.py
```

Script chỉ dùng thư viện chuẩn của Python, lần lượt kiểm tra `/health`, tạo thành viên, tạo khoản chi và đọc `/api/expenses/summary`. Kết quả cuối cùng là `PASS` nếu mọi bước thành công.

Có thể trỏ tới API khác bằng biến môi trường `API_BASE`:

```bash
set API_BASE=http://localhost:8000
python scripts/smoke_test.py
```

## API

Base URL local: `http://localhost:8000`

| Method | Path | Công dụng |
|---|---|---|
| GET | `/health` | Kiểm tra API còn sống |
| GET | `/api/members` | Danh sách thành viên |
| POST | `/api/members` | Thêm thành viên |
| DELETE | `/api/members/{id}` | Xóa thành viên (kèm các khoản chi của họ) |
| GET | `/api/expenses` | Danh sách khoản chi (lọc `?category=`) |
| POST | `/api/expenses` | Thêm khoản chi |
| GET | `/api/expenses/summary` | Tổng hợp theo danh mục và thành viên |

Xem chi tiết tại `docs/api-contract.md` hoặc Swagger <http://localhost:8000/docs>.

## Quy ước commit

Dạng `loại(phạm vi): mô tả ngắn bằng tiếng Việt`, ví dụ:

- `feat(api): thêm endpoint tổng hợp chi tiêu`
- `feat(ui): hiển thị thẻ tổng hợp`
- `docs: bổ sung hướng dẫn chạy`

## Quy trình làm việc nhóm

1. **Đồng bộ và tạo nhánh** trước khi làm việc:

   ```bash
   git checkout main
   git pull --rebase origin main
   git checkout -b <ten-nhanh>
   ```

   Đặt tên nhánh theo việc đang làm, ví dụ `docs/readme-qa` hoặc `feat/ui-summary`.

2. **Commit theo quy ước** ở mục trên, mỗi commit gắn với một thay đổi rõ ràng:

   ```bash
   git add <cac-tep-da-sua>
   git commit -m "docs: hoàn thiện README và smoke test"
   ```

3. **Cập nhật từ `main` trước khi push** để tránh lệch lịch sử:

   ```bash
   git pull --rebase origin main
   git push origin <ten-nhanh>
   ```

4. Mở Pull Request (hoặc merge vào `main` nếu nhóm thống nhất), không dùng `git push --force`. Nếu có conflict khi rebase, báo cả nhóm để cùng xử lý.
