"""API khoản chi."""

from fastapi import APIRouter, HTTPException, Query

from ..database import db
from ..schemas import ExpenseCreate

router = APIRouter(prefix="/api/expenses", tags=["expenses"])

EXPENSE_SELECT = """
SELECT e.id, e.title, e.amount, e.category, e.member_id,
       m.name AS member_name, e.created_at
FROM expenses e
JOIN members m ON m.id = e.member_id
"""


@router.get("")
def list_expenses(category: str | None = Query(default=None)) -> list[dict]:
    query = EXPENSE_SELECT
    params: list[str] = []
    if category:
        query += " WHERE e.category = ?"
        params.append(category)
    query += " ORDER BY e.id DESC"
    with db() as conn:
        rows = conn.execute(query, params).fetchall()
    return [dict(row) for row in rows]


@router.post("", status_code=201)
def create_expense(payload: ExpenseCreate) -> dict:
    with db() as conn:
        member = conn.execute(
            "SELECT id FROM members WHERE id = ?", (payload.member_id,)
        ).fetchone()
        if member is None:
            raise HTTPException(status_code=404, detail="Không tìm thấy thành viên")

        cursor = conn.execute(
            "INSERT INTO expenses (title, amount, category, member_id) VALUES (?, ?, ?, ?)",
            (
                payload.title.strip(),
                payload.amount,
                payload.category.strip(),
                payload.member_id,
            ),
        )
        row = conn.execute(
            EXPENSE_SELECT + " WHERE e.id = ?", (cursor.lastrowid,)
        ).fetchone()
    return dict(row)


@router.get("/summary")
def expense_summary() -> dict:
    with db() as conn:
        totals = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) AS total, COUNT(*) AS count FROM expenses"
        ).fetchone()
        by_category = conn.execute(
            """
            SELECT category, SUM(amount) AS total, COUNT(*) AS count
            FROM expenses
            GROUP BY category
            ORDER BY total DESC, category
            """
        ).fetchall()
        by_member = conn.execute(
            """
            SELECT e.member_id, m.name AS member_name,
                   SUM(e.amount) AS total, COUNT(*) AS count
            FROM expenses e
            JOIN members m ON m.id = e.member_id
            GROUP BY e.member_id, m.name
            ORDER BY total DESC, member_name
            """
        ).fetchall()
    return {
        "total": float(totals["total"]),
        "count": int(totals["count"]),
        "by_category": [dict(row) for row in by_category],
        "by_member": [dict(row) for row in by_member],
    }
