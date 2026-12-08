const API_BASE = window.API_BASE || "http://localhost:8000";

const els = {
  memberForm: document.getElementById("member-form"),
  memberName: document.getElementById("member-name"),
  memberList: document.getElementById("member-list"),
  expenseForm: document.getElementById("expense-form"),
  title: document.getElementById("title"),
  amount: document.getElementById("amount"),
  category: document.getElementById("category"),
  member: document.getElementById("member"),
  message: document.getElementById("message"),
  rows: document.getElementById("expense-rows"),
  empty: document.getElementById("empty"),
};

const formatVnd = (value) =>
  new Intl.NumberFormat("vi-VN", { style: "currency", currency: "VND" }).format(value);

function showMessage(text, kind = "ok") {
  els.message.textContent = text;
  els.message.className = `message ${kind}`;
}

async function api(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!response.ok) {
    let detail = `Lỗi ${response.status}`;
    try {
      const body = await response.json();
      if (body.detail) {
        detail = typeof body.detail === "string" ? body.detail : JSON.stringify(body.detail);
      }
    } catch (_) {
      /* giữ thông báo mặc định */
    }
    throw new Error(detail);
  }
  return response.status === 204 ? null : response.json();
}

function renderMembers(members) {
  els.memberList.replaceChildren();
  els.member.replaceChildren();

  if (members.length === 0) {
    const option = new Option("Chưa có thành viên", "");
    option.disabled = true;
    option.selected = true;
    els.member.add(option);
    return;
  }

  for (const member of members) {
    const item = document.createElement("li");
    item.textContent = `${member.name} · ${member.role}`;
    els.memberList.append(item);
    els.member.add(new Option(member.name, member.id));
  }
}

function renderExpenses(expenses) {
  els.rows.replaceChildren();
  els.empty.hidden = expenses.length > 0;

  for (const expense of expenses) {
    const row = document.createElement("tr");
    row.append(
      cell(expense.title),
      cell(expense.category),
      cell(expense.member_name),
      cell(formatVnd(expense.amount), "right"),
    );
    els.rows.append(row);
  }
}

function cell(text, className = "") {
  const td = document.createElement("td");
  td.textContent = text;
  if (className) td.className = className;
  return td;
}

async function loadMembers() {
  const members = await api("/api/members");
  renderMembers(members);
}

async function loadExpenses() {
  const expenses = await api("/api/expenses");
  renderExpenses(expenses);
}

els.memberForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await api("/api/members", {
      method: "POST",
      body: JSON.stringify({ name: els.memberName.value.trim() }),
    });
    els.memberName.value = "";
    await loadMembers();
    showMessage("Đã thêm thành viên.");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

els.expenseForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await api("/api/expenses", {
      method: "POST",
      body: JSON.stringify({
        title: els.title.value.trim(),
        amount: Number(els.amount.value),
        category: els.category.value,
        member_id: Number(els.member.value),
      }),
    });
    els.expenseForm.reset();
    await loadExpenses();
    showMessage("Đã thêm khoản chi.");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

async function init() {
  try {
    await loadMembers();
    await loadExpenses();
  } catch (error) {
    showMessage(`Không kết nối được API: ${error.message}`, "error");
  }
}

init();
