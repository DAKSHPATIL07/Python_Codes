from django.test import TestCase
from django.urls import reverse
from .models import Student

class StudentManagementTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            roll_no=1,
            name="Test Student",
            standard="10th",
            marks="85.50",
        )

    def test_student_list_page_loads(self):
        response = self.client.get(reverse("student_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Student")

    def test_student_detail_page_loads(self):
        response = self.client.get(reverse("student_detail", args=[self.student.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Student")

    def test_student_edit_page_loads(self):
        response = self.client.get(reverse("student_edit", args=[self.student.pk]))
        self.assertEqual(response.status_code, 200)
