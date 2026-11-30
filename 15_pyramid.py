# 1) pyramid Pattern
'''
0
0 1
0 1 2
0 1 2 3 
0 1 2 3 4
'''
for i in range(5):
    for j in range(i + 1):
        print(j, end=" ")
    print()


# 2) pyramid pattern starting from 1 
'''
1
1 2
1 2 3 
1 2 3 4
1 2 3 4 5
'''
for i in range(1,6):
    for j in range(i):
        print(j + 1, end= " ")
    print()


# 3) Reversing the number of given
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse number is:", reverse)


# 4) The Palindrome number
num = input("Enter a number: ")
rev = num[::-1]
if num == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# 5) Sum of First 10 Numbers
sum = 0
for i in range(1, 11):
    sum = sum + i
print("Sum is:", sum)

# 6) sum for user input
n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
    sum = sum + i
print("Sum is:", sum)

# 7) List of Numbers and Find Largest from the List
numbers = [10, 25, 5, 40, 15]
largest = max(numbers)
print("Largest number is:", largest)

# 0r Using For Loop to List of Numbers and find largest from it
numbers = [10, 25, 5, 40, 15]
largest = numbers[0]
for i in numbers:
    if i > largest:
        largest = i
print("Largest number is:", largest) 

# 8) Now for smallest numbers
numbers = [10,25,5,40,15]
smallest = numbers[0]
for i in numbers:
    if i < smallest:
        smallest = i
print("smallest number is:",smallest)


# 9) Count How Many Even and Odd Numbers in List
numbers = [10, 25, 5, 40, 15]
even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even numbers count:", even)
print("Odd numbers count:", odd)

# 10) write the simple function addition,subtraction,multiplication,division and passed two numbers as arguments
a = 10
b = 20

def addition(a, b):
    print("Addition:", a + b)

def subtraction(a, b):
    print("Subtraction:", a - b)

def multiplication(a, b):
    print("Multiplication:", a * b)

def division(a, b):
    print("Division:", a / b)

addition(a, b)
subtraction(a, b)
multiplication(a, b)
division(a, b)

# 11) Fahrenite to Celcius Code in Function way
def fahrenheit_to_celsius(f):
    c = (f - 32) * 5 / 9
    print("Temperature in Celsius:", c)
fahrenheit = 100
fahrenheit_to_celsius(fahrenheit)

# 12) Write The Fuction to calculate the area of a circle and pass argument as a Radius.
def area(radius, pi = 3.14):
    area = pi * radius * radius
    print("Area of Circle:", area)

area(5)
area(10)

# 13) simple interest code for it
def simple_interest(p, r, t):
    result = (p * r * t) / 100
    return result

p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest: "))
t = float(input("Enter Time in Years: "))

result = simple_interest(p,r,t)
print("Simple Interest: ",result)


# 14) Create a dictionary of 5 countries and their capitals
countries = {
    "India": "New Delhi",
    "USA": "Washington DC",
    "Japan": "Tokyo",
    "France": "Paris",
    "Australia": "Canberra"
}

# Print the dictionary
print(countries)

# 15) Create dictionary of countries and capitals
countries = {
    "India": "New Delhi",
    "USA": "Washington DC",
    "Japan": "Tokyo",
    "France": "Paris",
    "Australia": "Canberra"
}

# Take country name from user
country = input("Enter country name: ")

# Get capital using get() function
capital = countries.get(country, "Country not found")

print("Capital is:", capital)




# 16) Create a dictionary of students with their details
students = {
    1: {
        "Name": "Rahul",
        "ID": 101,
        "Age": 20,
        "Course": "Python",
        "Marks": 85
    },
    2: {
        "Name": "Amit",
        "ID": 102,
        "Age": 21,
        "Course": "Java",
        "Marks": 90
    },
    3: {
        "Name": "Priya",
        "ID": 103,
        "Age": 19,
        "Course": "SQL",
        "Marks": 95
    }
}
# Print student dictionary
print(students)


