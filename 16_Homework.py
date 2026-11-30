# Q1) Create a student dictionary

student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# i) Display complete dictionary
print("Student Details:", student)

# ii) Display student's age
print("Student Age:", student["Age"])

#Q2) Create a products dictionary

products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

# i) Display Mouse price
print("Mouse Price:", products["Mouse"])

# ii) Update Keyboard price
products["Keyboard"] = 1200

print("Updated Products:", products)

#Q3) def calculate_grade(marks):

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


marks = int(input("Enter Your Marks: "))

grade = calculate_grade(marks)

print("Your Grade:", grade)

#Q4 def reverse_number(num):

def reverse_number(num):
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse

number = int(input("Enter a Number: "))

result = reverse_number(number)

print("Reversed Number:", result)

