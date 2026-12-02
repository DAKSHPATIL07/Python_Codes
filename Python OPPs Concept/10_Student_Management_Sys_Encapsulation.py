# Student Management System using Encapsulation

class Student:
    def __init__(self, name, roll_no, marks):
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = marks

    def display(self):
        print("Name:", self.__name)
        print("Roll Number:", self.__roll_no)
        print("Marks:", self.__marks)
        print("-" * 20)

    def get_roll_no(self):
        return self.__roll_no


class StudentManagementSystem:
    def __init__(self):
        self.__studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.__studentsList.append(student)

    def display_students(self):
        if not self.__studentsList:
            print("No student records found.")
            return

        for student in self.__studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.__studentsList:
            if student.get_roll_no() == roll_no:
                student.display()
                return

        print("Student with roll number", roll_no, "not found.")


def main():
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))

            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
    