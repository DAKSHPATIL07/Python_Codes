from django.db.models.deletion import ProtectedError
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError

from .models import Category, MenuItem, Order
from .serializers import CategorySerializer, MenuItemSerializer, OrderSerializer


def dashboard_page(request):
    return render(request, "cafe_dashboard.html")


def menu_page(request):
    return render(request, "menu.html")


def orders_page(request):
    return render(request, "orders.html")


def add_order_page(request):
    return render(request, "add_order.html")


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError as error:
            raise ValidationError(
                {"category": "Delete or reassign this category's menu items first."}
            ) from error


class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.select_related("category").all()
    serializer_class = MenuItemSerializer

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError as error:
            raise ValidationError(
                {"menu_item": "This item is part of an order and cannot be deleted."}
            ) from error


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related("items__menu_item").all()
    serializer_class = OrderSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.query_params.get("status")
        if status:
            queryset = queryset.filter(status=status)
        return queryset
