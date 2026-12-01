# Q1) Create a class to perform addition, subtraction, multiplication and division using user input.

class Calculator:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print("Addition =", self.a + self.b)

    def sub(self):
        print("Subtraction =", self.a - self.b)

    def multiply(self):
        print("Multiplication =", self.a * self.b)

    def division(self):
        print("Division =", self.a / self.b)


# Take input from user
a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

# Create object
c1 = Calculator(a, b)

# Call all methods
c1.add()
c1.sub()
c1.multiply()
c1.division()




