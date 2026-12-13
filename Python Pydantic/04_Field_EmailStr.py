# Import BaseModel, EmailStr and Field from Pydantic
from pydantic import BaseModel, EmailStr, Field


# Create Product class using Pydantic BaseModel
class Product(BaseModel):

    # Title must be a string with minimum 3 and maximum 50 characters
    title: str = Field(min_length=3, max_length=50)

    # Price must be a float and greater than 0
    # Description explains the validation rule
    price: float = Field(gt=0, description="Must be Greater than 0")

    # EmailStr validates the email address format
    contact_email: EmailStr


# Create Product object and pass the values
item = Product(title="Laptop", price=99.56, contact_email="abc@gamil.com")

# Print all product details
print(item)

