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
docs/
  DU_AN_DEMO.md        # mô tả dự án
  phan-cong.md         # phân công
  api-contract.md      # hợp đồng API dùng chung
```

## Kiểm thử

```bash
cd backend
python -m pytest -q
```

## API

Base URL local: `http://localhost:8000`

| Method | Path | Công dụng |
|---|---|---|
| GET | `/health` | Kiểm tra API còn sống |
| GET | `/api/members` | Danh sách thành viên |
| POST | `/api/members` | Thêm thành viên |
| GET | `/api/expenses` | Danh sách khoản chi (lọc `?category=`) |
| POST | `/api/expenses` | Thêm khoản chi |
| GET | `/api/expenses/summary` | Tổng hợp theo danh mục và thành viên |

Xem chi tiết tại `docs/api-contract.md` hoặc Swagger <http://localhost:8000/docs>.

## Quy ước commit

Dạng `loại(phạm vi): mô tả ngắn bằng tiếng Việt`, ví dụ:

- `feat(api): thêm endpoint tổng hợp chi tiêu`
- `feat(ui): hiển thị thẻ tổng hợp`
- `docs: bổ sung hướng dẫn chạy`
