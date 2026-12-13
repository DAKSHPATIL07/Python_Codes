# Import BaseModel to create a Pydantic model
# Import ValidationError to handle data validation errors
from pydantic import BaseModel, ValidationError


# Create a User class using Pydantic's BaseModel
class User(BaseModel):

    id: int                 # ID must be an integer
    name: str               # Name must be a string
    is_active: bool = True  # Default value is True if not provided


try:
    # Create a User object
    # "abc" is passed as the ID, but an integer is expected
    # "daksh" is passed as the name, which is valid
    # Pydantic checks the data types and raises a validation error

    User(id="abc", name="daksh")

# Catch the validation error if the provided data is invalid
except ValidationError as e:

    # Print the details of the validation error
    print(e)


