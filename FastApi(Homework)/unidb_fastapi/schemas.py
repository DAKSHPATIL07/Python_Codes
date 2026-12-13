from pydantic import BaseModel, ConfigDict
from typing import Optional


class StudentCreate(BaseModel):
    student_id: int
    student_name: str
    gender: Optional[str] = None
    city: Optional[str] = None
    dept_id: Optional[int] = None
    admission_year: Optional[int] = None


class StudentResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)


class DepartmentResponse(BaseModel):
    dept_id: int
    dept_name: str
    hod: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class CourseResponse(BaseModel):
    course_id: int
    course_name: Optional[str] = None
    credits: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class EnrollmentResponse(BaseModel):
    enroll_id: int
    student_id: Optional[int] = None
    course_id: Optional[int] = None
    marks: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class StudentCourseResponse(BaseModel):
    student_name: str
    course_name: Optional[str] = None
    marks: Optional[int] = None
