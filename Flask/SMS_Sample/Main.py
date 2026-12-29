
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(title="Student Management System")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5001",
        "http://127.0.0.1:5001"
    ],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Student Model
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    marks: int

# Store student records
students = []

# Home API
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}

# Add Student
@app.post("/students")
def create_student(student: Student):

    for s in students:
        if s.id == student.id:
            raise HTTPException(
                status_code=400,
                detail="Student ID already exists"
            )

    students.append(student)

    return {
        "message": "Student added successfully",
        "data": student
    }

# View All Students
@app.get("/students")
def get_students():
    return students

# Search Student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student.id == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# Update Student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    if updated_student.id != student_id:
        raise HTTPException(
            status_code=400,
            detail="Student ID cannot be changed"
        )

    for index, student in enumerate(students):

        if student.id == student_id:
            students[index] = updated_student

            return {
                "message": "Student updated successfully",
                "data": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):

        if student.id == student_id:
            deleted_student = students.pop(index)

            return {
                "message": "Student deleted successfully",
                "data": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
