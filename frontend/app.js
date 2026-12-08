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
  summaryTotal: document.getElementById("summary-total"),
  summaryCount: document.getElementById("summary-count"),
  summaryTop: document.getElementById("summary-top"),
  summaryCategories: document.getElementById("summary-categories"),
  filterCategory: document.getElementById("filter-category"),
};

const formatVnd = (value) =>
  new Intl.NumberFormat("vi-VN", { style: "currency", currency: "VND" }).format(value);

const formatDateTime = (value) => {
  if (!value) return "—";
  const iso = value.includes("T") ? value : `${value.replace(" ", "T")}Z`;
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return value;
  return new Intl.DateTimeFormat("vi-VN", {
    dateStyle: "short",
    timeStyle: "short",
  }).format(date);
};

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

    const label = document.createElement("span");
    label.textContent = `${member.name} · ${member.role}`;

    const remove = document.createElement("button");
    remove.type = "button";
    remove.className = "chip-remove";
    remove.textContent = "×";
    remove.title = `Xóa ${member.name}`;
    remove.setAttribute("aria-label", `Xóa ${member.name}`);
    remove.addEventListener("click", () => deleteMember(member));

    item.append(label, remove);
    els.memberList.append(item);
    els.member.add(new Option(member.name, member.id));
  }
}

async function deleteMember(member) {
  const confirmed = window.confirm(
    `Xóa thành viên "${member.name}"? Các khoản chi của thành viên này cũng sẽ bị xóa.`,
  );
  if (!confirmed) return;

  try {
    await api(`/api/members/${member.id}`, { method: "DELETE" });
    await loadMembers();
    await loadSummary();
    await loadExpenses(els.filterCategory.value);
    showMessage("Đã xóa thành viên.");
  } catch (error) {
    showMessage(error.message, "error");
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
      cell(formatDateTime(expense.created_at)),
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

function syncFilterOptions(categories) {
  const current = els.filterCategory.value;
  const names = categories.map((entry) => entry.category);

  els.filterCategory.replaceChildren();
  els.filterCategory.add(new Option("Tất cả", ""));
  for (const name of names) {
    els.filterCategory.add(new Option(name, name));
  }

  if (names.includes(current)) {
    els.filterCategory.value = current;
  }
}

function renderSummary(summary) {
  els.summaryTotal.textContent = formatVnd(summary.total || 0);
  els.summaryCount.textContent = String(summary.count || 0);

  const categories = summary.by_category || [];
  els.summaryTop.textContent = categories.length > 0 ? categories[0].category : "—";

  els.summaryCategories.replaceChildren();
  if (categories.length === 0) {
    const item = document.createElement("li");
    item.className = "empty";
    item.textContent = "Chưa có dữ liệu.";
    els.summaryCategories.append(item);
  } else {
    for (const entry of categories) {
      const item = document.createElement("li");

      const name = document.createElement("span");
      name.className = "summary-name";
      name.textContent = entry.category;

      const amount = document.createElement("span");
      amount.className = "summary-amount";
      amount.textContent = formatVnd(entry.total);

      const count = document.createElement("span");
      count.className = "summary-count";
      count.textContent = `${entry.count} khoản`;

      item.append(name, amount, count);
      els.summaryCategories.append(item);
    }
  }

  syncFilterOptions(categories);
}

async function loadMembers() {
  const members = await api("/api/members");
  renderMembers(members);
}

async function loadExpenses(category = "") {
  const path = category
    ? `/api/expenses?category=${encodeURIComponent(category)}`
    : "/api/expenses";
  const expenses = await api(path);
  renderExpenses(expenses);
}

async function loadSummary() {
  try {
    const summary = await api("/api/expenses/summary");
    renderSummary(summary);
  } catch (error) {
    showMessage(`Không tải được tổng hợp: ${error.message}`, "error");
  }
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
    await loadExpenses(els.filterCategory.value);
    await loadSummary();
    showMessage("Đã thêm khoản chi.");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

els.filterCategory.addEventListener("change", async () => {
  try {
    await loadExpenses(els.filterCategory.value);
  } catch (error) {
    showMessage(error.message, "error");
  }
});

async function init() {
  try {
    await loadMembers();
  } catch (error) {
    showMessage(`Không tải được thành viên: ${error.message}`, "error");
  }

  await loadSummary();

  try {
    await loadExpenses(els.filterCategory.value);
  } catch (error) {
    showMessage(`Không tải được khoản chi: ${error.message}`, "error");
  }
}

init();
