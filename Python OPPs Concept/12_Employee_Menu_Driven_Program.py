# Employee Management System using Menu Driven Programming

# Class: Used to create Employee objects
class Employee:

    # Constructor: Initializes employee details
    def __init__(self, name, emp_id, salary):
        self.__name = name          # Encapsulation: Private variable
        self.__emp_id = emp_id      # Encapsulation: Private variable
        self.__salary = salary      # Encapsulation: Private variable

    # Method: Displays employee details
    def display(self):
        print("Name:", self.__name)
        print("Employee ID:", self.__emp_id)
        print("Salary:", self.__salary)
        print("-" * 20)

    # Getter Method: Accesses private employee ID
    def get_emp_id(self):
        return self.__emp_id

    # Setter/Modify Method: Updates employee details
    def modify(self, name, salary):
        self.__name = name
        self.__salary = salary


# Class: Manages all employee records
class EmployeeManagementSystem:

    # Constructor: Creates an empty employee list
    def __init__(self):
        self.__employeesList = []   # Private list (Encapsulation)

    # Add Employee Method
    def add_employee(self, name, emp_id, salary):
        employee = Employee(name, emp_id, salary)  # Creating object
        self.__employeesList.append(employee)      # append(): Adds employee to list
        print("Employee added successfully!")

    # Display All Employees Method
    def display_employees(self):
        if not self.__employeesList:  # Checks whether list is empty
            print("No employee records found.")
            return                    # Stops function execution

        for employee in self.__employeesList:  # For loop: Iterates through list
            employee.display()  # Calls display() method to show employee details

    # Find Employee Method
    def find_employee(self, emp_id):
        for employee in self.__employeesList:  # For loop: Searches employee list
            if employee.get_emp_id() == emp_id:  # Checks employee ID using getter method
                employee.display()  # Displays details of matching employee
                return  # Stops function after finding employee

        print("Employee not found.")  # Executes if employee ID is not found

    # Modify Employee Method
    def modify_employee(self, emp_id, name, salary):
        for employee in self.__employeesList:  # For loop: Searches employee list
            if employee.get_emp_id() == emp_id:  # Checks whether employee ID matches
                employee.modify(name, salary)  # Calls modify method to update details
                print("Employee details updated successfully!")
                return  # Stops function after updating employee

        print("Employee not found.")  # Executes if employee ID is not found

    # Delete Employee Method
    def delete_employee(self, emp_id):
        for employee in self.__employeesList:  # For loop: Searches employee list
            if employee.get_emp_id() == emp_id:  # Checks whether employee ID matches
                self.__employeesList.remove(employee)  # remove(): Deletes employee from list
                print("Employee deleted successfully!")
                return  # Stops function after deleting employee

        print("Employee not found.")  # Executes if employee ID is not found


# Main Function: Controls the complete program
def main():

    # Object Creation
    ems = EmployeeManagementSystem()

    # While Loop: Repeats menu until user exits
    while True:

        # Display Menu Options
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Find Employee by ID")
        print("4. Modify Employee Details")
        print("5. Delete Employee")
        print("6. Exit")

        # Input Function: Takes user choice
        choice = input("Enter your choice (1-6): ")

        # If-Elif-Else: Executes according to user choice
        if choice == "1":
            name = input("Enter employee name: ")
            emp_id = input("Enter employee ID: ")
            salary = float(input("Enter salary: "))
            ems.add_employee(name, emp_id, salary)

        elif choice == "2":
            ems.display_employees()

        elif choice == "3":
            emp_id = input("Enter employee ID to find: ")
            ems.find_employee(emp_id)

        elif choice == "4":
            emp_id = input("Enter employee ID to modify: ")
            name = input("Enter new name: ")
            salary = float(input("Enter new salary: "))
            ems.modify_employee(emp_id, name, salary)

        elif choice == "5":
            emp_id = input("Enter employee ID to delete: ")
            ems.delete_employee(emp_id)

        elif choice == "6":
            print("Exiting the program.")
            break  # Break: Stops the while loop

        else:
            print("Invalid choice! Please try again.")


# Checks whether this file is running directly
if __name__ == "__main__":
    main()  # Calls the main function