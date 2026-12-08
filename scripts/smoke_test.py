"""Smoke test nhanh cho API Sổ chi tiêu nhóm.

Chỉ dùng thư viện chuẩn của Python (urllib, json, os) nên không cần cài thêm gói.
Chạy khi API đang hoạt động:

    python scripts/smoke_test.py

Đổi địa chỉ API bằng biến môi trường API_BASE (mặc định http://localhost:8000).
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request

# Tránh lỗi UnicodeEncodeError khi cửa sổ terminal Windows dùng bảng mã cũ (cp1252...).
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")

API_BASE = os.getenv("API_BASE", "http://localhost:8000").rstrip("/")
TIMEOUT = 10


def request(method, path, payload=None):
    """Gửi request JSON và trả về (status_code, body)."""
    url = f"{API_BASE}{path}"
    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            raw = response.read().decode("utf-8")
            return response.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8")
        try:
            body = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            body = raw
        return error.code, body
    except urllib.error.URLError as error:
        raise RuntimeError(f"Không kết nối được {url}: {error.reason}") from error


def main():
    unique = int(time.time())
    member_name = f"Smoke Test {unique}"
    expense_title = f"Chi tiêu smoke test {unique}"

    status, body = request("GET", "/health")
    if status != 200 or not isinstance(body, dict) or body.get("status") != "ok":
        raise RuntimeError(f"/health trả về {status}: {body}")
    print(f"OK GET /health -> status={body['status']}")

    status, member = request("POST", "/api/members", {"name": member_name})
    if status != 201 or not isinstance(member, dict) or "id" not in member:
        raise RuntimeError(f"POST /api/members trả về {status}: {member}")
    member_id = member["id"]
    print(f"OK POST /api/members -> id={member_id}, name={member['name']}")

    status, expense = request(
        "POST",
        "/api/expenses",
        {
            "title": expense_title,
            "amount": 12345,
            "category": "Smoke Test",
            "member_id": member_id,
        },
    )
    if status != 201 or not isinstance(expense, dict) or "id" not in expense:
        raise RuntimeError(f"POST /api/expenses trả về {status}: {expense}")
    print(f"OK POST /api/expenses -> id={expense['id']}, amount={expense['amount']}")

    status, summary = request("GET", "/api/expenses/summary")
    if status != 200 or not isinstance(summary, dict):
        raise RuntimeError(f"GET /api/expenses/summary trả về {status}: {summary}")
    if summary.get("total", 0) <= 0:
        raise RuntimeError(f"total phải > 0, nhận được {summary.get('total')}")
    if summary.get("count", 0) <= 0:
        raise RuntimeError(f"count phải > 0, nhận được {summary.get('count')}")
    if not summary.get("by_category"):
        raise RuntimeError("by_category không được rỗng")
    print(
        "OK GET /api/expenses/summary -> "
        f"total={summary['total']}, count={summary['count']}, "
        f"danh mục={len(summary['by_category'])}"
    )

    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # noqa: BLE001 - smoke test cần báo mọi lỗi
        print(f"FAIL: {error}")
        raise SystemExit(1)
