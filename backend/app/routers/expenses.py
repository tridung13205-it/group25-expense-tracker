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
