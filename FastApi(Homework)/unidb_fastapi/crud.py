from sqlalchemy.orm import Session
import models
import schemas


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        student_id=student.student_id,
        student_name=student.student_name,
        gender=student.gender,
        city=student.city,
        dept_id=student.dept_id,
        admission_year=student.admission_year
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_students(db: Session):
    return db.query(models.Student).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()


def update_student(db: Session, student_id: int,
                   student: schemas.StudentCreate):
    db_student = get_student_by_id(db, student_id)

    if db_student:
        db_student.student_name = student.student_name
        db_student.gender = student.gender
        db_student.city = student.city
        db_student.dept_id = student.dept_id
        db_student.admission_year = student.admission_year

        db.commit()
        db.refresh(db_student)

    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student_by_id(db, student_id)

    if db_student:
        db.delete(db_student)
        db.commit()

    return db_student


def get_departments(db: Session):
    return db.query(models.Department).all()


def get_courses(db: Session):
    return db.query(models.Course).all()


def get_enrollments(db: Session):
    return db.query(models.Enrollment).all()

