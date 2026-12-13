# Import BaseModel, Field and EmailStr from Pydantic
from pydantic import BaseModel, Field, EmailStr


# Create teacher class using Pydantic BaseModel
class teacher(BaseModel):

    # Name must contain minimum 2 and maximum 50 characters
    name: str = Field(min_length=2, max_length=50)

    # Salary must be greater than 0 and less than 90000
    salary: float = Field(gt=0, lt=90000)

    # EmailStr validates the email address format
    email: EmailStr


# Create teacher object and pass teacher details
t1 = teacher(name="aohak", salary=6843.63, email="eaif@bua.com")

# Print all validated teacher details
print(t1)

