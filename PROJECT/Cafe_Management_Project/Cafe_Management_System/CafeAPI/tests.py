from django.test import TestCase
from rest_framework.test import APIClient

from .models import Category, MenuItem, Order


class CafePageTests(TestCase):
    def test_frontend_pages_load(self):
        for path in ["/", "/menu/", "/orders/", "/orders/add/"]:
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)


class CafeApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(name="Coffee")
        self.menu_item = MenuItem.objects.create(
            category=self.category,
            name="Flat white",
            description="Espresso with steamed milk",
            price="180.00",
        )

    def test_create_order_saves_price_and_calculates_total(self):
        response = self.client.post(
            "/api/orders/",
            {
                "customer_name": "Asha",
                "items": [{"menu_item": self.menu_item.id, "quantity": 2}],
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        order = Order.objects.get()
        self.assertEqual(order.total, 360)
        self.assertEqual(response.data["line_items"][0]["menu_item_name"], "Flat white")
        self.assertEqual(response.data["total"], "360.00")

    def test_order_requires_at_least_one_available_item(self):
        response = self.client.post(
            "/api/orders/",
            {"customer_name": "Asha", "items": []},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("items", response.data)
        self.assertEqual(Order.objects.count(), 0)

    def test_cannot_add_unavailable_menu_item_to_order(self):
        self.menu_item.is_available = False
        self.menu_item.save(update_fields=["is_available"])

        response = self.client.post(
            "/api/orders/",
            {
                "customer_name": "Asha",
                "items": [{"menu_item": self.menu_item.id, "quantity": 1}],
            },
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Order.objects.count(), 0)

    def test_order_status_can_be_updated(self):
        order = Order.objects.create(customer_name="Asha")

        response = self.client.patch(
            f"/api/orders/{order.id}/",
            {"status": Order.Status.PREPARING},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        order.refresh_from_db()
        self.assertEqual(order.status, Order.Status.PREPARING)
