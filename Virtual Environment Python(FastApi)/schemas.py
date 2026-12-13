from pydantic import BaseModel, ConfigDict


class EmployeeCreate(BaseModel):
    emp_name: str
    department: str
    salary: float


class EmployeeResponse(BaseModel):
    emp_id: int
    emp_name: str
    department: str
    salary: float

    model_config = ConfigDict(from_attributes=True)