# Import BaseModel from the Pydantic package
from pydantic import BaseModel

# Import Optional to allow a variable to have a value or None
from typing import Optional

# Create a User class using Pydantic's BaseModel
class User(BaseModel):

    age: int                   # Age must be an integer
    is_active: bool = True     # Boolean value; default is True
    nickname: Optional[str] = None  # Nickname can be a string or None


# Create a dictionary containing user data / email data
user_data = {
    "age": "25",               # String value; Pydantic converts it to integer
    "is_active": "true"        # String value; Pydantic converts it to boolean
}


# Pass dictionary values as keyword arguments to the User class
user = User(**user_data)

# Display age (Pydantic converts "25" into 25)
print(user.age)

# Convert the Pydantic object into a Python dictionary
print(user.model_dump())




