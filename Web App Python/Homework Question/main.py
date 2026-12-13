from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# HOME PAGE
@app.get("/")
async def home():
    return {"message": "Welcome to Student Management API"}


# DEFINE STUDENT MODEL
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float


# TEMPORARY STORAGE USING LIST
students = []


# CREATE - Add Student
@app.post("/students/")
async def create_student(student: Student):

    # Check if roll number already exists
    for s in students:
        if s.roll_no == student.roll_no:
            raise HTTPException(status_code=400, detail="Roll number already exists")

    students.append(student)  # Add student to the list

    return {"message": "Student added successfully", "student": student}


# READ - Display All Students
@app.get("/students/")
async def read_students():
    return students


# READ - Display Student by Roll Number
@app.get("/students/{roll_no}")
async def read_student(roll_no: int):

    for s in students:
        if s.roll_no == roll_no:  # Search student using roll number
            return {"student": s}

    raise HTTPException(status_code=404, detail="Student not found")


# UPDATE - Update Student Details
@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):

    for index, s in enumerate(students):
        if s.roll_no == roll_no:

            # Prevent duplicate roll numbers
            if student.roll_no != roll_no:
                for existing in students:
                    if existing.roll_no == student.roll_no:
                        raise HTTPException(
                            status_code=400,
                            detail="New roll number already exists"
                        )

            students[index] = student  # Replace old student details

            return {"message": "Student updated successfully", "student": student}

    raise HTTPException(status_code=404, detail="Student not found")


# DELETE - Delete Student
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):

    for index, s in enumerate(students):
        if s.roll_no == roll_no:

            deleted_student = students.pop(index)  # Remove student from list

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(status_code=404, detail="Student not found")