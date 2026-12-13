from pydantic import EmailStr, Field

from pydantic import BaseModel


class StudentRegistration(BaseModel):
    name:str = Field(min_length = 3,max_length =30)
    email:EmailStr
    age:int = Field(gt =18 )

name = input("Enter your name:")
email = input("Enter your Email:")
age = int(input("Enter you Age:"))

p1 = StudentRegistration(name=name,email=email,age = age)

print(p1)










