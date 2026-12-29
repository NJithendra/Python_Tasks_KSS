
const API = "http://127.0.0.1:8000/students";

// Display message
function showMessage(message, success = true) {
    const element = document.getElementById("message");
    element.textContent = message;
    element.style.color = success ? "green" : "red";
}

// Send API request
async function request(url, options = {}) {
    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok) {
        throw new Error(
            typeof data.detail === "string"
                ? data.detail
                : "Invalid student details"
        );
    }

    return data;
}

// Get student details from form
function getFormData() {
    const form = document.getElementById("studentForm");

    if (!form.reportValidity()) {
        throw new Error("Please fill all fields");
    }

    return {
        id: Number(document.getElementById("id").value),
        name: document.getElementById("name").value,
        age: Number(document.getElementById("age").value),
        course: document.getElementById("course").value,
        marks: Number(document.getElementById("marks").value)
    };
}

// Add student
document.getElementById("studentForm")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        try {
            const student = getFormData();

            const data = await request(API, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(student)
            });

            showMessage(data.message);
            document.getElementById("studentForm").reset();
            getStudents();

        } catch (error) {
            showMessage(error.message, false);
        }
    });

// View all students
async function getStudents() {
    try {
        const students = await request(API);
        displayStudents(students);

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Display students in table
function displayStudents(students) {
    const table = document.getElementById("studentTable");

    table.replaceChildren();

    if (students.length === 0) {
        const row = table.insertRow();
        const cell = row.insertCell();

        cell.colSpan = 6;
        cell.textContent = "No student records found";
        return;
    }

    students.forEach(student => {
        const row = table.insertRow();

        [
            student.id,
            student.name,
            student.age,
            student.course,
            student.marks
        ].forEach(value => {
            row.insertCell().textContent = value;
        });

        const actions = row.insertCell();

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit";
        editButton.onclick = () => editStudent(student.id);

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete";
        deleteButton.onclick = () => deleteStudent(student.id);

        actions.append(editButton, deleteButton);
    });
}

// Search student
async function searchStudent() {
    const id = document.getElementById("searchId").value;

    if (!id) {
        showMessage("Enter Student ID", false);
        return;
    }

    try {
        const student = await request(`${API}/${id}`);
        displayStudents([student]);
        showMessage("Student found");

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Edit student
async function editStudent(id) {
    try {
        const student = await request(`${API}/${id}`);

        document.getElementById("id").value = student.id;
        document.getElementById("name").value = student.name;
        document.getElementById("age").value = student.age;
        document.getElementById("course").value = student.course;
        document.getElementById("marks").value = student.marks;

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Update student
async function updateStudent() {
    try {
        const student = getFormData();

        const data = await request(`${API}/${student.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(student)
        });

        showMessage(data.message);
        document.getElementById("studentForm").reset();
        getStudents();

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Delete student
async function deleteStudent(id) {
    if (!confirm("Are you sure you want to delete this student?")) {
        return;
    }

    try {
        const data = await request(`${API}/${id}`, {
            method: "DELETE"
        });

        showMessage(data.message);
        getStudents();

    } catch (error) {
        showMessage(error.message, false);
    }
}

// Load all students
getStudents();
