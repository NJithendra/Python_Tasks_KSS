# ============================================================
# FastAPI Student Management System - MongoDB Atlas + MongoEngine
# pip install fastapi uvicorn mongoengine pymongo certifi
# Run: uvicorn main:app --reload
# ============================================================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from mongoengine import connect, Document, IntField, StringField
import certifi

# ------------------------------------------------------------
#  FastAPI App
# ------------------------------------------------------------
app = FastAPI()

# ------------------------------------------------------------
# MongoDB Atlas Connection
# ------------------------------------------------------------
MONGO_URL = "mongodb+srv://jithendra_db_user:jithu123@jithu.epngh2w.mongodb.net/student_db?retryWrites=true&w=majority"
connect(host=MONGO_URL, tlsCAFile=certifi.where())

# ------------------------------------------------------------
#  MongoDB Model
# ------------------------------------------------------------
class StudentDB(Document):
    id = IntField(primary_key=True)
    name = StringField(required=True)
    age = IntField(required=True)
    course = StringField(required=True)
    marks = IntField(required=True)

    meta = {
        "collection": "students"
    }

# ------------------------------------------------------------
#  Pydantic Schema
# ------------------------------------------------------------
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    marks: int

# Convert a MongoDB document into a dictionary
def to_dict(student):
    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

# ------------------------------------------------------------
#  Home Route
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}

# ------------------------------------------------------------
#  1. CREATE STUDENT
# ------------------------------------------------------------
@app.post("/students")
def create_student(student: Student):

    # Check duplicate ID
    existing = StudentDB.objects(id=student.id).first()

    if existing:
        raise HTTPException(status_code=400, detail="ID already exists")

    new_student = StudentDB(
        id=student.id,
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    new_student.save()

    return {"message": "Student added successfully", "data": student}

# ------------------------------------------------------------
#  2. READ ALL STUDENTS
# ------------------------------------------------------------
@app.get("/students")
def get_students():

    data = [to_dict(student) for student in StudentDB.objects()]

    return {"count": len(data), "data": data}

# ------------------------------------------------------------
#  3. READ SINGLE STUDENT
# ------------------------------------------------------------
@app.get("/students/{student_id}")
def get_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return to_dict(student)

# ------------------------------------------------------------
#  4. UPDATE STUDENT
# ------------------------------------------------------------
@app.put("/students/{student_id}")
def update_student(student_id: int, updated: Student):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course
    student.marks = updated.marks

    student.save()

    return {"message": "Updated successfully", "data": to_dict(student)}

# ------------------------------------------------------------
#  5. DELETE STUDENT
# ------------------------------------------------------------
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    student = StudentDB.objects(id=student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    deleted = to_dict(student)
    student.delete()

    return {"message": "Deleted successfully", "data": deleted}
