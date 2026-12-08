"""Kiểu dữ liệu đầu vào của API."""

from pydantic import BaseModel, Field


class MemberCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    role: str = Field(default="Thành viên", max_length=40)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    amount: float = Field(gt=0)
    category: str = Field(default="Khác", max_length=40)
    member_id: int
