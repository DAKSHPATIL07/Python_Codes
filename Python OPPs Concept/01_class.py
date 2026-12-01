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


#Q5) Creating an Object
# Create a Course class and display details of two courses.

class Course:

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def course_details(self):
        print("Course Name:", self.course_name)
        print("Duration:", self.duration, "Years")


my_course = Course("IT", 4)
my_course2 = Course("BE", 5)

print("----- First Course -----")
my_course.course_details()

print("\n----- Second Course -----")
my_course2.course_details()


#Q6) Bank Code

class Bank:
    def __init__(self,ac_no,amt):
        self.ac_no = ac_no
        self.bal = bal

    def deposit(self,amount):
        self.bal += amount
        print("Balance =", self.bal)

    def get_balance(self):
        print("Balance =", self.bal)

#i/p - ac no, balance
ac_no = 1000
bal = 2000
amount = 3000

b1 = Bank(ac_no,bal)
b1.deposit(amount)

