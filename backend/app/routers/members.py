"""API thành viên nhóm."""

from fastapi import APIRouter, HTTPException

from ..database import db
from ..schemas import MemberCreate

router = APIRouter(prefix="/api/members", tags=["members"])


@router.get("")
def list_members() -> list[dict]:
    with db() as conn:
        rows = conn.execute("SELECT id, name, role FROM members ORDER BY id").fetchall()
    return [dict(row) for row in rows]


@router.post("", status_code=201)
def create_member(payload: MemberCreate) -> dict:
    with db() as conn:
        cursor = conn.execute(
            "INSERT INTO members (name, role) VALUES (?, ?)",
            (payload.name.strip(), payload.role.strip()),
        )
        row = conn.execute(
            "SELECT id, name, role FROM members WHERE id = ?", (cursor.lastrowid,)
        ).fetchone()
    return dict(row)


@router.delete("/{member_id}", status_code=204)
def delete_member(member_id: int) -> None:
    with db() as conn:
        cursor = conn.execute("DELETE FROM members WHERE id = ?", (member_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Không tìm thấy thành viên")
