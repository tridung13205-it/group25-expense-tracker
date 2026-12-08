"""Kiểm thử API cơ bản."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="session")
def member_id(client):
    response = client.post(
        "/api/members", json={"name": "Người kiểm thử", "role": "QA"}
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_member(client):
    response = client.post("/api/members", json={"name": "An"})
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "An"
    assert body["role"] == "Thành viên"
    assert body["id"] > 0


def test_list_members(client, member_id):
    response = client.get("/api/members")
    assert response.status_code == 200
    ids = [member["id"] for member in response.json()]
    assert member_id in ids


def test_create_expense(client, member_id):
    response = client.post(
        "/api/expenses",
        json={
            "title": "Ăn trưa",
            "amount": 50000,
            "category": "Ăn uống",
            "member_id": member_id,
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["amount"] == 50000
    assert body["member_name"] == "Người kiểm thử"


def test_list_expenses_filter_by_category(client, member_id):
    client.post(
        "/api/expenses",
        json={"title": "Vé xe", "amount": 20000, "category": "Di chuyển", "member_id": member_id},
    )
    response = client.get("/api/expenses", params={"category": "Di chuyển"})
    assert response.status_code == 200
    assert all(item["category"] == "Di chuyển" for item in response.json())


def test_expense_rejects_invalid_amount(client, member_id):
    response = client.post(
        "/api/expenses",
        json={"title": "Sai", "amount": 0, "member_id": member_id},
    )
    assert response.status_code == 422


def test_expense_unknown_member(client):
    response = client.post(
        "/api/expenses",
        json={"title": "Mồ côi", "amount": 10000, "member_id": 999999},
    )
    assert response.status_code == 404


def test_expense_summary(client, member_id):
    client.post(
        "/api/expenses",
        json={"title": "Cà phê", "amount": 30000, "category": "Ăn uống", "member_id": member_id},
    )
    client.post(
        "/api/expenses",
        json={"title": "Gửi xe", "amount": 5000, "category": "Di chuyển", "member_id": member_id},
    )

    expenses = client.get("/api/expenses").json()
    response = client.get("/api/expenses/summary")

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == len(expenses)
    assert body["total"] == sum(item["amount"] for item in expenses)

    expected_by_category = {}
    for item in expenses:
        bucket = expected_by_category.setdefault(item["category"], {"total": 0, "count": 0})
        bucket["total"] += item["amount"]
        bucket["count"] += 1
    for row in body["by_category"]:
        assert row["total"] == expected_by_category[row["category"]]["total"]
        assert row["count"] == expected_by_category[row["category"]]["count"]

    totals = [row["total"] for row in body["by_category"]]
    assert totals == sorted(totals, reverse=True)

    expected_by_member = {}
    for item in expenses:
        bucket = expected_by_member.setdefault(item["member_id"], {"total": 0, "count": 0})
        bucket["total"] += item["amount"]
        bucket["count"] += 1
    for row in body["by_member"]:
        assert row["total"] == expected_by_member[row["member_id"]]["total"]
        assert row["count"] == expected_by_member[row["member_id"]]["count"]


def test_delete_member_cascades_expenses(client):
    created = client.post("/api/members", json={"name": "Thành viên sẽ xóa"})
    assert created.status_code == 201
    member_id = created.json()["id"]

    expense = client.post(
        "/api/expenses",
        json={
            "title": "Chi tiêu sẽ xóa",
            "amount": 15000,
            "category": "Kiểm thử",
            "member_id": member_id,
        },
    )
    assert expense.status_code == 201
    expense_id = expense.json()["id"]

    deleted = client.delete(f"/api/members/{member_id}")
    assert deleted.status_code == 204

    members = client.get("/api/members").json()
    assert all(member["id"] != member_id for member in members)

    expenses = client.get("/api/expenses").json()
    assert all(item["id"] != expense_id for item in expenses)


def test_delete_unknown_member_returns_404(client):
    response = client.delete("/api/members/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Không tìm thấy thành viên"
