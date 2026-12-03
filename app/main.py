from decimal import Decimal
from datetime import date, datetime, time, timedelta
from typing import Annotated
from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl
from fastapi import Cookie, FastAPI, HTTPException, Header, Query
from uuid import UUID


app = FastAPI()


class StudentCreate(BaseModel):
    name: str = Field(min_length=3)
    email: EmailStr
    instrument: str = Field(max_length=30)
    level: str
    is_active: bool = True
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "name": "Daniel Okafor",
                    "email": "daniel@example.com",
                    "instrument": "voice",
                    "level": "intermediate",
                    "is_active": True,
                }
            ]
        }
    )


class Student(BaseModel):
    id: int
    name: str
    email: EmailStr
    instrument: str
    level: str
    is_active: bool


class StudentFilter(BaseModel):
    instrument: str | None = None
    level: str | None = None
    is_active: bool | None = None


class LessonCreate(BaseModel):
    student_id: int
    instrument: str
    lesson_date: datetime
    duration_minutes: int


class StudentProfile(BaseModel):
    student_id: int
    date_of_birth: date
    enrollment_date: datetime


class LessonSchedule(BaseModel):
    student_id: int
    lesson_date: date
    start_time: time
    end_time: time


class LessonDuration(BaseModel):
    student_id: int
    duration: timedelta


class CourseCreate(BaseModel):
    course_name: str
    instrument: str
    duration: timedelta
    price: Decimal


class Course(BaseModel):
    course_id: UUID
    course_name: str
    instrument: str
    duration: timedelta


class TeacherCreate(BaseModel):
    name: str
    email: EmailStr
    instruments: set[str]
    years_of_experience: int


class CourseResource(BaseModel):
    course_name: str
    resource_url: HttpUrl
    description: str


class PreferenceCookies(BaseModel):
    theme: str
    language: str


class StudentRequestheader(BaseModel):
    user_agent: str
    accept_language: str
    content_type: str


students = [
    {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "instrument": "piano",
        "level": "beginner",
        "is_active": True,
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "email": "jane@example.com",
        "instrument": "voice",
        "level": "intermediate",
        "is_active": False,
    },
    {
        "id": 3,
        "name": "David James",
        "email": "david@example.com",
        "instrument": "piano",
        "level": "advanced",
        "is_active": True,
    },
    {
        "id": 4,
        "name": "Mary Johnson",
        "email": "mary@example.com",
        "instrument": "voice",
        "level": "beginner",
        "is_active": False,
    },
    {
        "id": 5,
        "name": "Michael Brown",
        "email": "michael@example.com",
        "instrument": "piano",
        "level": "intermediate",
        "is_active": True,
    },
]


@app.get("/")
async def read_root():
    return {"hello": "world"}


@app.get("/students")
async def get_student(filters: Annotated[StudentFilter, Query()]):

    filtered_students = students

    if filters.instrument is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["instrument"] == filters.instrument
        ]
    if filters.level is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["level"] == filters.level
        ]
    if filters.is_active is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["is_active"] == filters.is_active
        ]

    return filtered_students


@app.get("/preferences")
async def get_preferences(preferences: Annotated[PreferenceCookies, Cookie()]):
    return preferences


@app.get("/student-request")
async def Get_student_request(headers: Annotated[StudentRequestheader, Header()]):
    return headers


@app.get("/students/{student_id}")
async def get_student_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")


@app.post("/students", status_code=201)
async def create_student(student: StudentCreate):

    new_student = student.model_dump()

    new_student["id"] = max((s["id"] for s in students), default=0) + 1
    students.append(new_student)
    return new_student
