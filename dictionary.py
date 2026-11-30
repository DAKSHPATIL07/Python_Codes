# Dictionary

#code 1
# fruits = {
#     1: "Apple",
#     2: "Banana",
#     3: "Mango",
#     4: "Orange"
# }


# #code 2
# fruits = {
#     1: "Apple",
#     2: "Banana",
#     3: "Mango",
#     4: "Orange",
#     5: "Grapes"
# }

#Code 3
# # Dictionaries

# student_dict ={
#     "Roll_No":52,
#     "name":"aryan",
#     "std":"TE",
#     "marks":90
# }
# roll_get = student_dict.get("Roll_No")
# print(student_dict)
# print("Using get function :- ",roll_get)

# student_keyadd = student_dict["School"]= "Saraswati"
# print("Add new key:-",student_dict)

# allkey = student_dict.keys()
# print(allkey)

# allvalue = student_dict.values()
# print(allvalue)



# Employee Dictinory with key-value pairs(answers are written in this only not written ins acess dictionary file)

employees = {
    "emp_id": 101,
    "emp_name": "Alex",
    "emp_dept": "Engineering",
    "emp_salary": 75000,
    "emp_exp": "4 years"
}

# Q1. Add a new key-value pair emp_joinDt : 2025
employees["emp_joinDt"] = 2025

# Q2. Print employees' dept
print(employees["emp_dept"])

# Q3. Print all keys one by one
for key in employees:
    print(key)

# Q4. Print all values one by one
for value in employees.values():
    print(value)

