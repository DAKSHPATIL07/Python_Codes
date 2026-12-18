const API = "/api/orders/";
const rows = document.querySelector("#orders-rows");
const message = document.querySelector("#orders-message");
const statuses = ["pending", "preparing", "ready", "completed", "cancelled"];

async function request(url, options) {
    const response = await fetch(url, options);
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || `Request failed (${response.status}).`);
    return data;
}

function money(value) {
    return `₹${Number(value).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
}

function addCell(row, value) {
    const cell = document.createElement("td");
    cell.textContent = value;
    row.append(cell);
    return cell;
}

async function load() {
    message.textContent = "";
    try {
        const filter = document.querySelector("#status-filter").value;
        const orders = await request(`${API}${filter ? `?status=${encodeURIComponent(filter)}` : ""}`);
        rows.replaceChildren();
        if (!orders.length) {
            const row = document.createElement("tr");
            const empty = addCell(row, "No orders match this filter.");
            empty.colSpan = 6;
            empty.className = "empty";
            rows.append(row);
            return;
        }
        orders.forEach((order) => {
            const row = document.createElement("tr");
            addCell(row, `#${order.id}`);
            addCell(row, order.customer_name);
            const itemCell = document.createElement("td");
            const list = document.createElement("ul");
            list.className = "order-lines";
            order.line_items.forEach((item) => {
                const line = document.createElement("li");
                line.textContent = `${item.quantity} × ${item.menu_item_name}`;
                list.append(line);
            });
            itemCell.append(list);
            row.append(itemCell);
            addCell(row, money(order.total));
            addCell(row, new Date(order.created_at).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" }));
            const statusCell = document.createElement("td");
            const select = document.createElement("select");
            select.className = "status-select";
            select.setAttribute("aria-label", `Status for order ${order.id}`);
            statuses.forEach((status) => select.add(new Option(status[0].toUpperCase() + status.slice(1), status)));
            select.value = order.status;
            select.addEventListener("change", async () => {
                select.disabled = true;
                try {
                    await request(`${API}${order.id}/`, {
                        method: "PATCH",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ status: select.value }),
                    });
                } catch (error) {
                    message.textContent = error.message;
                    select.value = order.status;
                } finally {
                    select.disabled = false;
                }
            });
            statusCell.append(select);
            row.append(statusCell);
            rows.append(row);
        });
    } catch (error) {
        message.textContent = `Could not load orders: ${error.message}`;
    }
}

document.querySelector("#status-filter").addEventListener("change", load);
load();
