from datetime import date

from django.test import TestCase
from rest_framework.test import APIClient

from .models import GymMember


class GymMemberApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.member_data = {
            "member_name": "Asha Patel",
            "email": "asha@example.com",
            "phone": "9876543210",
            "gender": "Female",
            "date_of_birth": "2000-05-15",
            "membership_type": "Monthly",
            "start_date": "2026-01-01",
            "end_date": "2026-01-31",
            "monthly_fee": "1500.00",
            "trainer_name": "Neha Singh",
            "status": "Active",
        }

    def test_create_and_list_member(self):
        response = self.client.post(
            "/api/members/",
            self.member_data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(GymMember.objects.count(), 1)
        self.assertEqual(
            self.client.get("/api/members/").data[0]["email"],
            "asha@example.com",
        )

    def test_reject_end_date_before_start_date(self):
        self.member_data["end_date"] = "2025-12-31"

        response = self.client.post(
            "/api/members/",
            self.member_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("end_date", response.data)

    def test_reject_future_date_of_birth(self):
        self.member_data["date_of_birth"] = "2099-01-01"

        response = self.client.post(
            "/api/members/",
            self.member_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("date_of_birth", response.data)


class DashboardTests(TestCase):
    def test_dashboard_loads(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Gym members")
        self.assertContains(response, 'href="/static/CSS/style.')
        self.assertContains(response, 'src="/static/JS/script.')

