from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from database import Base


class Department(Base):
    __tablename__ = "departments"

    dept_id = Column(Integer, primary_key=True)
    dept_name = Column(String(50), unique=True, nullable=False)
    hod = Column(String(50))


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    student_name = Column(String(50), nullable=False)
    gender = Column(Enum("Male", "Female"))
    city = Column(String(50))
    dept_id = Column(Integer, ForeignKey("departments.dept_id"))
    admission_year = Column(Integer)


class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True)
    course_name = Column(String(50))
    credits = Column(Integer)


class Enrollment(Base):
    __tablename__ = "enrollments"

    enroll_id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.student_id"))
    course_id = Column(Integer, ForeignKey("courses.course_id"))
    marks = Column(Integer)
