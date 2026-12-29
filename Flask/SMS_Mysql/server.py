
# ============================================================
# STUDENT MANAGEMENT SYSTEM (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy pymysql email-validator
# ============================================================

import os
from typing import Generator

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, declarative_base, sessionmaker

# -------------------------------------------------------------------
# DATABASE CONFIGURATION
# Set DATABASE_URL as an environment variable in production.
# Example: mysql+pymysql://username:password@localhost:3306/student_db
# -------------------------------------------------------------------

from sqlalchemy.engine import URL

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username="student_app",
    password=os.environ["STUDENT_DB_PASSWORD"],
    host="localhost",
    port=3306,
    database="student_db"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


# -------------------------------------------------------------------
# DATABASE MODEL
# -------------------------------------------------------------------

class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(254), nullable=False, unique=True, index=True)
    phone_number = Column(String(15), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(100), nullable=False)
    marks = Column(Float, nullable=False)


# -------------------------------------------------------------------
# REQUEST / RESPONSE SCHEMAS
# -------------------------------------------------------------------

class StudentCreate(BaseModel):
    id: int = Field(gt=0, description="Student ID must be positive")
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: EmailStr
    phone_number: str = Field(
        pattern=r"^\+?[0-9]{10,14}$",
        description="10 to 14 digits, with an optional + at the start",
    )
    age: int = Field(gt=0, le=120)
    course: str = Field(min_length=1, max_length=100)
    marks: float = Field(ge=0, le=100)

    model_config = ConfigDict(str_strip_whitespace=True)


class StudentResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)


# -------------------------------------------------------------------
# FASTAPI APPLICATION
# -------------------------------------------------------------------

app = FastAPI(
    title="Student Management System API",
    description="CRUD REST API using FastAPI, SQLAlchemy and MySQL.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5001",
        "http://localhost:5001",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)


@app.on_event("startup")
def create_database_tables() -> None:
    """Create the students table if it does not already exist."""
    Base.metadata.create_all(bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Provide one database session per request and always close it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_student_or_404(student_id: int, db: Session) -> StudentDB:
    student = db.query(StudentDB).filter(StudentDB.id == student_id).first()
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )
    return student


# -------------------------------------------------------------------
# HOME / HEALTH CHECK
# -------------------------------------------------------------------

@app.get("/")
def home():
    return {"message": "Student Management System - FastAPI + MySQL", "status": "running"}


# -------------------------------------------------------------------
# CREATE STUDENT
# -------------------------------------------------------------------

@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(StudentDB).filter(StudentDB.id == student.id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student ID already exists",
        )

    new_student = StudentDB(**student.model_dump())
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student ID or email already exists",
        )
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while adding the student",
        )

    return {
        "message": "Student added successfully",
        "data": StudentResponse.model_validate(new_student),
    }


# -------------------------------------------------------------------
# READ ALL STUDENTS
# -------------------------------------------------------------------

@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).order_by(StudentDB.id.asc()).all()
    return {
        "count": len(students),
        "data": [StudentResponse.model_validate(student) for student in students],
    }


# -------------------------------------------------------------------
# READ ONE STUDENT
# -------------------------------------------------------------------

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return get_student_or_404(student_id, db)


# -------------------------------------------------------------------
# UPDATE STUDENT
# -------------------------------------------------------------------

@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    updated_student: StudentCreate,
    db: Session = Depends(get_db),
):
    student = get_student_or_404(student_id, db)

    if updated_student.id != student_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student ID cannot be changed",
        )

    student.first_name = updated_student.first_name
    student.last_name = updated_student.last_name
    student.email = updated_student.email
    student.phone_number = updated_student.phone_number
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists",
        )
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while updating the student",
        )

    return {
        "message": "Student updated successfully",
        "data": StudentResponse.model_validate(student),
    }


# -------------------------------------------------------------------
# DELETE STUDENT
# -------------------------------------------------------------------

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_or_404(student_id, db)

    try:
        db.delete(student)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error while deleting the student",
        )

    return {"message": "Student deleted successfully"}
