
// Get HTML elements
const studentForm = document.getElementById("studentForm");
const studentTable = document.getElementById("studentTable");
const message = document.getElementById("message");
const studentCount = document.getElementById("studentCount");

// Store student records
let students = [];

// Form submit event
studentForm.addEventListener("submit", function (event) {

    event.preventDefault();

    // Get input values
    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const dob = document.getElementById("dob").value;
    const gender = document.getElementById("gender").value;
    const city = document.getElementById("city").value.trim();
    const rollNumber = document.getElementById("rollNumber").value.trim();
    const course = document.getElementById("course").value;

    // Empty field validation
    if (!name || !email || !phone || !dob || !gender ||
        !city || !rollNumber || !course) {
        alert("Please fill in all student details!");
        return;
    }

    // Email validation
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {
        alert("Enter a valid email address!");
        return;
    }

    // Phone validation
    if (!/^\d{10}$/.test(phone)) {
        alert("Phone number must contain exactly 10 digits!");
        return;
    }

    // Roll number validation
    if (rollNumber.length < 2) {
        alert("Roll number must contain at least 2 characters!");
        return;
    }

    // Date validation
    const birthDate = new Date(dob + "T00:00:00");

    if (isNaN(birthDate.getTime()) || birthDate >= new Date()) {
        alert("Enter a valid date of birth in the past!");
        return;
    }

    // Duplicate roll number validation
    const duplicate = students.some(function (student) {
        return student.rollNumber.toLowerCase() === rollNumber.toLowerCase();
    });

    if (duplicate) {
        alert("This roll number is already registered!");
        return;
    }

    // Create student object
    const student = {
        name,
        email,
        phone,
        dob,
        gender,
        city,
        rollNumber,
        course
    };

    // Add student record
    students.push(student);

    // Update output
    displayStudents();

    // Success alert
    alert("Student Registered Successfully!");

    message.textContent = "Student registered successfully!";
    message.style.color = "green";

    // Reset form
    studentForm.reset();
});


// Display student records
function displayStudents() {

    // Clear previous output
    studentTable.innerHTML = "";

    // Display every student
    students.forEach(function (student, index) {

        const row = document.createElement("tr");

        const values = [
            index + 1,
            student.name,
            student.email,
            student.phone,
            student.dob,
            student.gender,
            student.city,
            student.rollNumber,
            student.course
        ];

        values.forEach(function (value) {

            const cell = document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);
        });

        studentTable.appendChild(row);
    });

    // Update total student count
    studentCount.textContent = "Total Students: " + students.length;
}


