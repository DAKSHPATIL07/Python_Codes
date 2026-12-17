const API_URL = "/api/members/";
const rows = document.querySelector("#member-rows");
const dialog = document.querySelector("#member-dialog");
const form = document.querySelector("#member-form");
const formError = document.querySelector("#form-error");
const pageMessage = document.querySelector("#page-message");
const saveButton = document.querySelector("#save-member");
let members = [];
let editingId = null;

function showPageMessage(message = "") {
    pageMessage.textContent = message;
}

function formatDate(value) {
    return new Date(`${value}T00:00:00`).toLocaleDateString(undefined, {
        year: "numeric",
        month: "short",
        day: "numeric",
    });
}

function makeCell(text) {
    const cell = document.createElement("td");
    cell.textContent = text;
    return cell;
}

function renderMembers() {
    const search = document.querySelector("#member-search").value.trim().toLowerCase();
    const visibleMembers = members.filter((member) =>
        [
            member.member_name,
            member.email,
            member.phone,
            member.membership_type,
            member.trainer_name,
            member.status,
        ].some((value) => value.toLowerCase().includes(search)),
    );

    rows.replaceChildren();
    if (!visibleMembers.length) {
        const row = document.createElement("tr");
        const cell = makeCell(members.length ? "No matching members found." : "No members yet. Add your first member.");
        cell.colSpan = 8;
        cell.className = "empty-state";
        row.append(cell);
        rows.append(row);
        return;
    }

    visibleMembers.forEach((member) => {
        const row = document.createElement("tr");
        const identity = document.createElement("td");
        const name = document.createElement("span");
        name.className = "member-name";
        name.textContent = member.member_name;
        const email = document.createElement("span");
        email.className = "member-email";
        email.textContent = member.email;
        identity.append(name, email);
        row.append(identity);
        row.append(makeCell(member.phone));
        row.append(makeCell(member.membership_type));
        row.append(makeCell(`${formatDate(member.start_date)} – ${formatDate(member.end_date)}`));
        row.append(makeCell(`₹${Number(member.monthly_fee).toLocaleString("en-IN", { minimumFractionDigits: 2 })}`));
        row.append(makeCell(member.trainer_name));

        const statusCell = document.createElement("td");
        const status = document.createElement("span");
        status.className = `status status-${member.status.toLowerCase()}`;
        status.textContent = member.status;
        statusCell.append(status);
        row.append(statusCell);

        const actions = document.createElement("td");
        actions.className = "row-actions";
        const editButton = document.createElement("button");
        editButton.className = "text-button";
        editButton.type = "button";
        editButton.textContent = "Edit";
        editButton.addEventListener("click", () => openEditDialog(member));
        const deleteButton = document.createElement("button");
        deleteButton.className = "text-button delete";
        deleteButton.type = "button";
        deleteButton.textContent = "Delete";
        deleteButton.addEventListener("click", () => deleteMember(member));
        actions.append(editButton, deleteButton);
        row.append(actions);
        rows.append(row);
    });
}

function renderStats() {
    document.querySelector("#total-count").textContent = members.length;
    document.querySelector("#active-count").textContent = members.filter((member) => member.status === "Active").length;
    document.querySelector("#pending-count").textContent = members.filter((member) => member.status === "Pending").length;
    document.querySelector("#expired-count").textContent = members.filter((member) => member.status === "Expired").length;
}

async function loadMembers() {
    showPageMessage("");
    try {
        const response = await fetch(API_URL);
        if (!response.ok) throw new Error(`Could not load members (${response.status}).`);
        members = await response.json();
        renderStats();
        renderMembers();
    } catch (error) {
        showPageMessage(error.message);
        rows.replaceChildren();
        const row = document.createElement("tr");
        const cell = makeCell("Member data could not be loaded. Check your database connection and try again.");
        cell.colSpan = 8;
        cell.className = "empty-state";
        row.append(cell);
        rows.append(row);
    }
}

function openAddDialog() {
    editingId = null;
    form.reset();
    form.elements.status.value = "Active";
    document.querySelector("#form-title").textContent = "Add member";
    saveButton.textContent = "Save member";
    formError.textContent = "";
    dialog.showModal();
}

function openEditDialog(member) {
    editingId = member.id;
    form.reset();
    Object.entries(member).forEach(([key, value]) => {
        if (form.elements.namedItem(key)) form.elements.namedItem(key).value = value;
    });
    document.querySelector("#form-title").textContent = "Edit member";
    saveButton.textContent = "Save changes";
    formError.textContent = "";
    dialog.showModal();
}

async function deleteMember(member) {
    if (!window.confirm(`Delete ${member.member_name}? This cannot be undone.`)) return;
    try {
        const response = await fetch(`${API_URL}${member.id}/`, { method: "DELETE" });
        if (!response.ok) throw new Error(`Could not delete member (${response.status}).`);
        await loadMembers();
    } catch (error) {
        showPageMessage(error.message);
    }
}

function getErrorMessage(data) {
    return Object.entries(data)
        .map(([field, messages]) => `${field}: ${Array.isArray(messages) ? messages.join(" ") : messages}`)
        .join(" ");
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    formError.textContent = "";
    saveButton.disabled = true;
    const memberData = Object.fromEntries(new FormData(form).entries());
    const url = editingId ? `${API_URL}${editingId}/` : API_URL;

    try {
        const response = await fetch(url, {
            method: editingId ? "PUT" : "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(memberData),
        });
        const data = response.status === 204 ? {} : await response.json();
        if (!response.ok) throw new Error(getErrorMessage(data) || "Could not save member.");
        dialog.close();
        await loadMembers();
    } catch (error) {
        formError.textContent = error.message;
    } finally {
        saveButton.disabled = false;
    }
});

document.querySelector("#add-member-button").addEventListener("click", openAddDialog);
document.querySelector("#close-dialog").addEventListener("click", () => dialog.close());
document.querySelector("#cancel-dialog").addEventListener("click", () => dialog.close());
document.querySelector("#member-search").addEventListener("input", renderMembers);

loadMembers();
