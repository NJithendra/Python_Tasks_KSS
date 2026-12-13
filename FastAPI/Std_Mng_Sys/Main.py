
import uvicorn
if __name__ == "__Main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Q1: Create FastAPI Application
app = FastAPI()

# Temporary storage
students = []
next_id = 1


# Student Model
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# Home Page
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}


# Q2: Add Student
@app.post("/students", status_code=201)
def add_student(student: Student):
    global next_id

    new_student = {
        "id": next_id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

    students.append(new_student)
    next_id += 1

    return {"message": "Student added successfully"}


# Q3: Get All Students
@app.get("/students")
def get_all_students():
    return students


# Q4: Get Student By ID
@app.get("/students/{id}")
def get_student(id: int):

    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# Q5: Update Student
@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):

    for student in students:
        if student["id"] == id:

            student["name"] = updated_student.name
            student["age"] = updated_student.age
            student["course"] = updated_student.course
            student["marks"] = updated_student.marks

            return {"message": "Student updated successfully"}

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# Q6: Delete Student
@app.delete("/students/{id}")
def delete_student(id: int):

    for student in students:
        if student["id"] == id:

            students.remove(student)

            return {"message": "Student deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
