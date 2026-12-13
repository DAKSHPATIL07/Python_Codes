from sqlalchemy.orm import Session
import models
import schemas


# CREATE - Add a new Employee
def create_employee(db: Session, employee: schemas.EmployeeCreate):
    new_employee = models.Employee(
        emp_name=employee.emp_name,
        department=employee.department,
        salary=employee.salary
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# READ - Get all Employees
def get_employees(db: Session):
    return db.query(models.Employee).all()


# READ - Get Employee by ID
def get_employee(db: Session, emp_id: int):
    return db.query(models.Employee).filter(
        models.Employee.emp_id == emp_id
    ).first()


# UPDATE - Update Employee details
def update_employee(db: Session, emp_id: int, employee: schemas.EmployeeCreate):
    existing_employee = get_employee(db, emp_id)

    if existing_employee:
        existing_employee.emp_name = employee.emp_name
        existing_employee.department = employee.department
        existing_employee.salary = employee.salary

        db.commit()
        db.refresh(existing_employee)

    return existing_employee


# DELETE - Delete Employee
def delete_employee(db: Session, emp_id: int):
    existing_employee = get_employee(db, emp_id)

    if existing_employee:
        db.delete(existing_employee)
        db.commit()

    return existing_employee



