#Q1) Simple Person class
class Person:
    dept = "AIML"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age


p1 = Person("Daksh", 20)

print("Name =", p1.name)
print("Age =", p1.age)
print("Department =", p1.dept)

# Q2) Create a class named Circle with radius as input.
# Create a function to calculate and display the area of a circle.

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        result = 3.14 * self.radius * self.radius
        print("Area of Circle:", result)


radius = float(input("Enter Radius: "))

c1 = Circle(radius)
c1.area()

#Q3) Math package to convert decimal digit into 2 digit 

import math

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        result = math.pi * self.radius * self.radius
        print("Area of Circle:", round(result, 2))


radius = float(input("Enter Radius: "))

c1 = Circle(radius)
c1.area()

# Q4) Create a Course class to display course information.

class Course:
    clg = "Saraswati"

    def __init__(self, course, duration):
        self.course = course
        self.duration = duration

    def showinfo(self):
        print("My course is:", self.course)
        print("Duration of course:", self.duration)
        print("College Name:", self.clg)


c1 = Course("AIML", "4 Years")
c1.showinfo()
