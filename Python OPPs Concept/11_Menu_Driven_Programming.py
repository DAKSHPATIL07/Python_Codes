# Student Management System using Encapsulation and Menu Driven Programming

# Class: Used to create Student objects
class Student:

    # Constructor: Initializes student details
    def __init__(self, name, roll_no, marks):
        self.__name = name          # Encapsulation: Private variable
        self.__roll_no = roll_no    # Encapsulation: Private variable
        self.__marks = marks        # Encapsulation: Private variable

    # Method: Displays student details
    def display(self):
        print("Name:", self.__name)
        print("Roll Number:", self.__roll_no)
        print("Marks:", self.__marks)
        print("-" * 20)

    # Getter Method: Accesses private roll number
    def get_roll_no(self):
        return self.__roll_no

    # Setter/Modify Method: Updates student details
    def modify(self, name, marks):
        self.__name = name
        self.__marks = marks


# Class: Manages all student records
class StudentManagementSystem:

    # Constructor: Creates an empty student list
    def __init__(self):
        self.__studentsList = []  # Private list (Encapsulation)

    # Add Student Method
    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)  # Creating object
        self.__studentsList.append(student)      # append(): Adds student to list
        print("Student added successfully!")

    # Display All Students Method
    def display_students(self):
        if not self.__studentsList:  # Checks whether list is empty
            print("No student records found.")
            return                   # Stops function execution

        for student in self.__studentsList:  # For loop: Iterates through list
            student.display()                # Calls display method

    # Find Student Method
    def find_student(self, roll_no):
        for student in self.__studentsList:  # For loop: Searches student list
            if student.get_roll_no() == roll_no:  # Checks student roll number
                student.display()  # Displays matching student details
                return             # Stops function execution

        print("Student not found.")  # Executes if student is not found

    # Modify Student Method
    def modify_student(self, roll_no):
        for student in self.__studentsList:  # For loop: Searches student list
            if student.get_roll_no() == roll_no:  # Checks student roll number
                name = input("Enter new name: ")  # Takes new student name
                marks = float(input("Enter new marks: "))  # Converts marks to float
                student.modify(name, marks)  # Calls modify method to update details
                print("Student updated successfully!")
                return  # Stops function execution

        print("Student not found.")  # Executes if student is not found


# Main Function: Controls the complete program
def main():

    # Object Creation
    sms = StudentManagementSystem()

    # The Menu Driven Programming starts from this part, where While Loop is used.
    while True:  # While loop: Repeats menu until user exits

        # Display Menu Options
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student")
        print("4. Modify Student")
        print("5. Exit")

        # Input Function: Takes user choice
        choice = input("Enter your choice (1-5): ")

        # If-Elif-Else: Executes according to user choice
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)  # Calls add student method

        elif choice == "2":
            sms.display_students()  # Calls display students method

        elif choice == "3":
            roll_no = input("Enter roll number: ")
            sms.find_student(roll_no)  # Calls find student method

        elif choice == "4":
            roll_no = input("Enter roll number to modify: ")
            sms.modify_student(roll_no)  # Calls modify student method

        elif choice == "5":
            print("Exiting program. Goodbye!")
            break  # Break: Stops the while loop

        else:
            print("Invalid choice! Please enter 1 to 5.")


# Checks whether this file is running directly
if __name__ == "__main__":
    main()  # Calls the main function