const API = "/api/";
const menuRows = document.querySelector("#menu-rows");
const message = document.querySelector("#menu-message");
let categories = [];
let menuItems = [];

async function request(url, options) {
    const response = await fetch(url, options);
    const data = response.status === 204 ? null : await response.json();
    if (!response.ok) {
        const details = data && typeof data === "object"
            ? Object.values(data).flat().join(" ")
            : "";
        throw new Error(details || `Request failed (${response.status}).`);
    }
    return data;
}

function price(value) {
    return `₹${Number(value).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
}

function addCell(row, value) {
    const cell = document.createElement("td");
    cell.textContent = value;
    row.append(cell);
    return cell;
}

function renderCategories() {
    const select = document.querySelector("#menu-category");
    const selected = select.value;
    select.replaceChildren(new Option("Choose category", ""));
    categories.forEach((category) => select.add(new Option(category.name, category.id)));
    if (categories.some((category) => String(category.id) === selected)) select.value = selected;

    const list = document.querySelector("#category-list");
    list.replaceChildren();
    categories.forEach((category) => {
        const item = document.createElement("li");
        item.textContent = category.name;
        list.append(item);
    });
}

function renderMenu() {
    menuRows.replaceChildren();
    if (!menuItems.length) {
        const row = document.createElement("tr");
        const empty = addCell(row, "No menu items yet.");
        empty.colSpan = 5;
        empty.className = "empty";
        menuRows.append(row);
        return;
    }
    menuItems.forEach((item) => {
        const row = document.createElement("tr");
        addCell(row, item.name);
        addCell(row, item.category_name);
        addCell(row, price(item.price));
        const availability = document.createElement("td");
        const label = document.createElement("label");
        label.className = "availability";
        const toggle = document.createElement("input");
        toggle.type = "checkbox";
        toggle.checked = item.is_available;
        toggle.setAttribute("aria-label", `${item.is_available ? "Mark unavailable" : "Mark available"}: ${item.name}`);
        toggle.addEventListener("change", async () => {
            toggle.disabled = true;
            try {
                await request(`${API}menu/${item.id}/`, {
                    method: "PATCH",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ is_available: toggle.checked }),
                });
                item.is_available = toggle.checked;
            } catch (error) {
                toggle.checked = !toggle.checked;
                message.textContent = error.message;
            } finally {
                toggle.disabled = false;
            }
        });
        label.append(toggle, document.createTextNode(item.is_available ? "Available" : "Unavailable"));
        availability.append(label);
        row.append(availability);
        const actionCell = document.createElement("td");
        const remove = document.createElement("button");
        remove.className = "button secondary";
        remove.type = "button";
        remove.textContent = "Delete";
        remove.addEventListener("click", async () => {
            if (!window.confirm(`Delete ${item.name}?`)) return;
            try {
                await request(`${API}menu/${item.id}/`, { method: "DELETE" });
                await load();
            } catch (error) {
                message.textContent = error.message;
            }
        });
        actionCell.append(remove);
        row.append(actionCell);
        menuRows.append(row);
    });
}

async function load() {
    message.textContent = "";
    try {
        [categories, menuItems] = await Promise.all([
            request(`${API}categories/`),
            request(`${API}menu/`),
        ]);
        renderCategories();
        renderMenu();
    } catch (error) {
        message.textContent = `Could not load menu data: ${error.message}`;
    }
}

document.querySelector("#category-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    message.textContent = "";
    const form = event.currentTarget;
    const button = form.querySelector("button");
    button.disabled = true;
    try {
        await request(`${API}categories/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name: form.elements.name.value.trim() }),
        });
        form.reset();
        await load();
    } catch (error) {
        message.textContent = error.message;
    } finally {
        button.disabled = false;
    }
});

document.querySelector("#menu-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    message.textContent = "";
    const form = event.currentTarget;
    const button = form.querySelector("button");
    button.disabled = true;
    const data = Object.fromEntries(new FormData(form).entries());
    data.category = Number(data.category);
    data.is_available = true;
    try {
        await request(`${API}menu/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data),
        });
        form.reset();
        await load();
    } catch (error) {
        message.textContent = error.message;
    } finally {
        button.disabled = false;
    }
});

load();
