# Create a Company class and inherit it into Employee class to display employee details.
class Company:
    def __init__(self, company_name):
        self.company_name = company_name


class Employee(Company):
    def __init__(self, emp_name, company_name):
        super().__init__(company_name)  # Passes company_name up to Company.__init__
        self.emp_name = emp_name

    def info(self):
        print(f"{self.emp_name} works at {self.company_name}")


emp = Employee("Soul", "JP Morgan")
emp.info()



