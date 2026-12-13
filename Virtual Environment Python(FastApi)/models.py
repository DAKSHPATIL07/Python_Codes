from sqlalchemy import Column, Integer, String, Float
from database import Base


# Create Employee table model
class Employee(Base):
    __tablename__ = "Employee"

    emp_id = Column(Integer, primary_key=True, autoincrement=True)
    emp_name = Column(String(100), nullable=False)
    department = Column(String(50))
    salary = Column(Float)