#1)  Teachers Code - Nested Model

from pydantic import BaseModel


# Create Address model
class Address(BaseModel):
    city: str
    zip_code: str


# Create Customer model with nested Address model
class Customer(BaseModel):
    name: str
    address: Address


# Store customer and address details in a dictionary
data = {
    "name": "Charlie",
    "address": {
        "city": "Mumbai",
        "zip_code": "400703"
    }
}

# Unpack dictionary and create Customer object
customer = Customer(**data)

# Print customer's city using nested model
print(customer.address.city)





#2) AI SLOPE

'''
# Import BaseModel and Field from Pydantic
from pydantic import BaseModel, Field


# Create City class
class City(BaseModel):
    city_name: str
    state: str
    pincode: int


# Create Customer class
class Customer(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0)

    # Nested field: Customer contains City object
    city: City


# Create customer object with nested city details
c1 = Customer(
    name="Rahul",
    age=25,
    city={
        "city_name": "Mumbai",
        "state": "Maharashtra",
        "pincode": 400001
    }
)

# Print customer details
print(c1)

# Convert customer object into dictionary
print(c1.model_dump())'''
