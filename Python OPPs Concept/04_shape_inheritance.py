# Q1) Create a Shape class and inherit it into Circle to calculate area and diameter.

import math

class Shape:

    def __init__(self, radius):
        self.radius = radius

class Circle(Shape):

    def area(self):
        result = math.pi * self.radius * self.radius
        print("Area of Circle:", round(result, 2))

    def diameter(self):
        print("Diameter of Circle:", 2 * self.radius)


radius = float(input("Enter Radius: "))

c1 = Circle(radius)

c1.area()
c1.diameter()

