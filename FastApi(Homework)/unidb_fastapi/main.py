from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import crud
from database import SessionLocal, engine

app = FastAPI()

models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/students/", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate,
                   db: Session = Depends(get_db)):
    if crud.get_student_by_id(db, student.student_id):
        raise HTTPException(status_code=400, detail="Student ID already exists")
    return crud.create_student(db, student)


@app.get("/students/", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student: schemas.StudentCreate,
                   db: Session = Depends(get_db)):
    updated_student = crud.update_student(db, student_id, student)

    if not updated_student:
        raise HTTPException(status_code=404, detail="Student not found")

    return updated_student


@app.delete("/students/{student_id}", response_model=schemas.StudentResponse)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted_student = crud.delete_student(db, student_id)

    if not deleted_student:
        raise HTTPException(status_code=404, detail="Student not found")

    return deleted_student


@app.get("/departments/", response_model=list[schemas.DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return crud.get_departments(db)


@app.get("/courses/", response_model=list[schemas.CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@app.get("/enrollments/", response_model=list[schemas.EnrollmentResponse])
def get_enrollments(db: Session = Depends(get_db)):
    return crud.get_enrollments(db)

