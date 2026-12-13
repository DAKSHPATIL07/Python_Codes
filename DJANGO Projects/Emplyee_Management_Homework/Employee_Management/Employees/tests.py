from django.test import TestCase
from django.urls import reverse
from .models import Department, Employee


class EmployeeManagementTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(dept_name="IT")
        self.employee = Employee.objects.create(
            emp_name="Test Employee",
            emp_salary="45000.00",
            emp_experience=2,
            department=self.department,
        )

    def test_employee_list_page_loads(self):
        response = self.client.get(reverse("employee_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Employee")

    def test_employee_detail_page_loads(self):
        response = self.client.get(reverse("employee_detail", args=[self.employee.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Employee")

    def test_employee_edit_page_loads(self):
        response = self.client.get(reverse("employee_edit", args=[self.employee.pk]))
        self.assertEqual(response.status_code, 200)
