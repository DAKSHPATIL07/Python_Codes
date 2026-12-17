const API_URL = `http://${window.location.hostname || "127.0.0.1"}:8000/api/employees/`;

const employeeForm = document.getElementById("employeeForm");
const employeeTable = document.getElementById("employeeTable");
const employeeId = document.getElementById("employeeId");
const totalEmployees = document.getElementById("totalEmployees");
const apiStatus = document.getElementById("apiStatus");
const directorySummary = document.getElementById("directorySummary");
const message = document.getElementById("message");
const submitButton = document.getElementById("submitButton");
const cancelButton = document.getElementById("cancelButton");
const refreshButton = document.getElementById("refreshButton");
const searchInput = document.getElementById("searchInput");
const formTitle = document.getElementById("formTitle");

let employees = [];

function showMessage(text = "", type = "") {
    message.textContent = text;
    message.className = type ? `message ${type}` : "message";
}

function setApiStatus(connected) {
    apiStatus.textContent = connected ? "Connected" : "Unavailable";
    apiStatus.classList.toggle("offline", !connected);
}

function describeError(data, status) {
    if (data && typeof data === "object") {
        const details = Object.entries(data)
            .map(([field, value]) => {
                const text = Array.isArray(value) ? value.join(", ") : String(value);
                return `${field}: ${text}`;
            })
            .join(" | ");

        if (details) {
            return details;
        }
    }

    return `Request failed (${status}).`;
}

async function apiRequest(url, options = {}) {
    const headers = new Headers(options.headers || {});
    if (options.body) {
        headers.set("Content-Type", "application/json");
    }

    let response;
    try {
        response = await fetch(url, { ...options, headers });
    } catch (error) {
        throw new Error(`Could not reach the API at ${API_URL}. Start Django with "python manage.py runserver".`);
    }

    const contentType = response.headers.get("content-type") || "";
    let data = null;
    if (response.status !== 204) {
        if (contentType.includes("application/json")) {
            data = await response.json();
        } else {
            data = await response.text();
        }
    }

    if (!response.ok) {
        throw new Error(describeError(data, response.status));
    }

    return data;
}

function setTableMessage(text) {
    employeeTable.replaceChildren();
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 9;
    cell.className = "table-message";
    cell.textContent = text;
    row.appendChild(cell);
    employeeTable.appendChild(row);
}

function getVisibleEmployees() {
    const query = searchInput.value.trim().toLowerCase();
    if (!query) {
        return employees;
    }

    return employees.filter(employee =>
        [
            employee.id,
            employee.name,
            employee.email,
            employee.phone,
            employee.department,
            employee.designation
        ].some(value => String(value ?? "").toLowerCase().includes(query))
    );
}

function displayEmployees() {
    const visibleEmployees = getVisibleEmployees();
    totalEmployees.textContent = String(employees.length);
    directorySummary.textContent = searchInput.value.trim()
        ? `Showing ${visibleEmployees.length} of ${employees.length} employees`
        : `${employees.length} employee${employees.length === 1 ? "" : "s"} registered`;

    if (visibleEmployees.length === 0) {
        setTableMessage(employees.length ? "No employees match your search." : "No employee records yet.");
        return;
    }

    employeeTable.replaceChildren();
    visibleEmployees.forEach(employee => {
        const row = document.createElement("tr");
        const values = [
            employee.id,
            employee.name,
            employee.email,
            employee.phone,
            employee.department,
            employee.designation,
            `₹${Number(employee.salary).toLocaleString("en-IN", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            })}`,
            employee.joining_date
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        const actions = document.createElement("td");
        const editButton = document.createElement("button");
        editButton.type = "button";
        editButton.className = "edit-button";
        editButton.textContent = "Edit";
        editButton.setAttribute("aria-label", `Edit ${employee.name}`);
        editButton.addEventListener("click", () => editEmployee(employee.id));

        const deleteButton = document.createElement("button");
        deleteButton.type = "button";
        deleteButton.className = "delete-button";
        deleteButton.textContent = "Delete";
        deleteButton.setAttribute("aria-label", `Delete ${employee.name}`);
        deleteButton.addEventListener("click", () => deleteEmployee(employee.id));

        actions.append(editButton, deleteButton);
        row.appendChild(actions);
        employeeTable.appendChild(row);
    });
}

async function loadEmployees() {
    setTableMessage("Loading employee records…");
    try {
        const result = await apiRequest(API_URL);
        employees = Array.isArray(result) ? result : result.results || [];
        setApiStatus(true);
        displayEmployees();
    } catch (error) {
        employees = [];
        totalEmployees.textContent = "—";
        directorySummary.textContent = "Employee records could not be loaded.";
        setTableMessage("Unable to load employee records.");
        setApiStatus(false);
        showMessage(error.message, "error");
        console.error("Unable to load employee records:", error);
    }
}

function getFormData() {
    return {
        name: document.getElementById("name").value.trim(),
        email: document.getElementById("email").value.trim(),
        phone: document.getElementById("phone").value.trim(),
        department: document.getElementById("department").value.trim(),
        designation: document.getElementById("designation").value.trim(),
        salary: document.getElementById("salary").value,
        joining_date: document.getElementById("joining_date").value
    };
}

function resetForm() {
    employeeForm.reset();
    employeeId.value = "";
    formTitle.textContent = "Add an employee";
    submitButton.textContent = "Add employee";
    cancelButton.textContent = "Clear form";
}

function editEmployee(id) {
    const employee = employees.find(item => String(item.id) === String(id));
    if (!employee) {
        showMessage("That employee record could not be found.", "error");
        return;
    }

    employeeId.value = employee.id;
    document.getElementById("name").value = employee.name || "";
    document.getElementById("email").value = employee.email || "";
    document.getElementById("phone").value = employee.phone || "";
    document.getElementById("department").value = employee.department || "";
    document.getElementById("designation").value = employee.designation || "";
    document.getElementById("salary").value = employee.salary || "";
    document.getElementById("joining_date").value = employee.joining_date || "";
    formTitle.textContent = "Edit employee";
    submitButton.textContent = "Save changes";
    cancelButton.textContent = "Cancel edit";
    showMessage(`Editing ${employee.name}.`);
    document.getElementById("employeeFormSection").scrollIntoView({ behavior: "smooth" });
}

employeeForm.addEventListener("submit", async event => {
    event.preventDefault();
    if (!employeeForm.reportValidity()) {
        return;
    }

    const id = employeeId.value;
    const url = id ? `${API_URL}${encodeURIComponent(id)}/` : API_URL;
    const method = id ? "PUT" : "POST";
    submitButton.disabled = true;
    submitButton.textContent = id ? "Saving…" : "Adding…";

    try {
        await apiRequest(url, {
            method,
            body: JSON.stringify(getFormData())
        });
        resetForm();
        showMessage(id ? "Employee updated successfully." : "Employee added successfully.", "success");
        await loadEmployees();
    } catch (error) {
        showMessage(error.message, "error");
        console.error("Unable to save employee:", error);
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = employeeId.value ? "Save changes" : "Add employee";
    }
});

async function deleteEmployee(id) {
    const employee = employees.find(item => String(item.id) === String(id));
    if (!window.confirm(`Delete ${employee ? employee.name : "this employee"}? This cannot be undone.`)) {
        return;
    }

    try {
        await apiRequest(`${API_URL}${encodeURIComponent(id)}/`, { method: "DELETE" });
        if (String(employeeId.value) === String(id)) {
            resetForm();
        }
        showMessage("Employee deleted successfully.", "success");
        await loadEmployees();
    } catch (error) {
        showMessage(error.message, "error");
        console.error("Unable to delete employee:", error);
    }
}

cancelButton.addEventListener("click", () => {
    resetForm();
    showMessage("Form cleared.");
});

refreshButton.addEventListener("click", () => {
    searchInput.value = "";
    showMessage();
    loadEmployees();
});

searchInput.addEventListener("input", displayEmployees);

loadEmployees();
