# Import EmailStr and Field from Pydantic
from pydantic import EmailStr, Field

# Import BaseModel to create a Pydantic model
from pydantic import BaseModel


# Create StudentRegistration class using BaseModel
class StudentRegistration(BaseModel):

    # Name must contain minimum 3 and maximum 30 characters
    name: str = Field(min_length=3, max_length=30)

    # EmailStr validates the email address format
    email: EmailStr

    # Age must be greater than 18
    age: int = Field(gt=18)


# Create student object and pass registration details
p1 = StudentRegistration(
    name="daksh",
    email="anc@gmail.com",
    age=20
)

# Print all validated student details
print(p1)




