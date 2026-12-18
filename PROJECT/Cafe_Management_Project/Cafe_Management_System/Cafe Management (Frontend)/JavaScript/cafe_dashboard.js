const API = "/api/";

async function getJson(url) {
    const response = await fetch(url);
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `Request failed (${response.status}).`);
    return data;
}

function price(value) {
    return `₹${Number(value).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
}

function formatTime(value) {
    return new Date(value).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
}

function cell(text) {
    const element = document.createElement("td");
    element.textContent = text;
    return element;
}

async function loadDashboard() {
    const message = document.querySelector("#dashboard-message");
    try {
        const [menu, orders] = await Promise.all([
            getJson(`${API}menu/`),
            getJson(`${API}orders/`),
        ]);
        document.querySelector("#menu-count").textContent = menu.length;
        document.querySelector("#available-count").textContent = menu.filter((item) => item.is_available).length;
        const today = new Date().toDateString();
        const todaysOrders = orders.filter((order) => new Date(order.created_at).toDateString() === today);
        document.querySelector("#orders-today").textContent = todaysOrders.length;
        document.querySelector("#open-orders").textContent = orders.filter(
            (order) => !["completed", "cancelled"].includes(order.status),
        ).length;

        const rows = document.querySelector("#recent-orders");
        rows.replaceChildren();
        if (!orders.length) {
            const row = document.createElement("tr");
            const empty = cell("No orders yet.");
            empty.colSpan = 5;
            empty.className = "empty";
            row.append(empty);
            rows.append(row);
            return;
        }
        orders.slice(0, 5).forEach((order) => {
            const row = document.createElement("tr");
            row.append(cell(`#${order.id}`), cell(order.customer_name), cell(formatTime(order.created_at)));
            const statusCell = cell(order.status);
            const badge = document.createElement("span");
            badge.className = `status ${order.status}`;
            badge.textContent = order.status;
            statusCell.replaceChildren(badge);
            row.append(statusCell, cell(price(order.total)));
            rows.append(row);
        });
    } catch (error) {
        message.textContent = `Could not load dashboard data: ${error.message}`;
    }
}

loadDashboard();
