const API = "/api/";
const menuContainer = document.querySelector("#order-menu");
const message = document.querySelector("#order-message");
const totalLabel = document.querySelector("#order-total");
let availableItems = [];

async function loadMenu() {
    try {
        const response = await fetch(`${API}menu/`);
        if (!response.ok) throw new Error(`Request failed (${response.status}).`);
        availableItems = (await response.json()).filter((item) => item.is_available);
        menuContainer.replaceChildren();
        if (!availableItems.length) {
            const empty = document.createElement("p");
            empty.className = "empty";
            empty.textContent = "There are no available menu items. Add or enable items on the menu page first.";
            menuContainer.append(empty);
            return;
        }
        availableItems.forEach((item) => {
            const row = document.createElement("label");
            row.className = "menu-choice";
            const name = document.createElement("span");
            name.className = "menu-choice-name";
            name.textContent = item.name;
            const price = document.createElement("span");
            price.className = "menu-choice-price";
            price.textContent = `₹${Number(item.price).toFixed(2)}`;
            const quantity = document.createElement("input");
            quantity.type = "number";
            quantity.min = "0";
            quantity.max = "99";
            quantity.value = "0";
            quantity.dataset.itemId = item.id;
            quantity.dataset.price = item.price;
            quantity.setAttribute("aria-label", `Quantity for ${item.name}`);
            quantity.addEventListener("input", updateTotal);
            row.append(name, price, quantity);
            menuContainer.append(row);
        });
    } catch (error) {
        message.textContent = `Could not load menu: ${error.message}`;
    }
}

function selectedItems() {
    return [...menuContainer.querySelectorAll('input[type="number"]')]
        .map((input) => ({ menu_item: Number(input.dataset.itemId), quantity: Number(input.value) }))
        .filter((item) => item.quantity > 0);
}

function updateTotal() {
    const total = [...menuContainer.querySelectorAll('input[type="number"]')]
        .reduce((sum, input) => sum + Number(input.dataset.price) * Number(input.value || 0), 0);
    totalLabel.textContent = `₹${total.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
}

document.querySelector("#order-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    message.textContent = "";
    const form = event.currentTarget;
    const items = selectedItems();
    if (!items.length) {
        message.textContent = "Choose at least one menu item.";
        return;
    }
    const button = document.querySelector("#submit-order");
    button.disabled = true;
    try {
        const response = await fetch(`${API}orders/`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                customer_name: form.elements.customer_name.value.trim(),
                notes: form.elements.notes.value.trim(),
                items,
            }),
        });
        const data = await response.json();
        if (!response.ok) {
            const details = data && typeof data === "object"
                ? Object.entries(data).map(([field, errors]) => `${field}: ${[].concat(errors).join(" ")}`).join(" ")
                : "";
            throw new Error(details || `Request failed (${response.status}).`);
        }
        window.location.assign("/orders/");
    } catch (error) {
        message.textContent = error.message;
    } finally {
        button.disabled = false;
    }
});

loadMenu();
