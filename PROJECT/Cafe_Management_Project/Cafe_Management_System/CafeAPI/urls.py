from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    MenuItemViewSet,
    OrderViewSet,
    add_order_page,
    dashboard_page,
    menu_page,
    orders_page,
)

router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("menu", MenuItemViewSet)
router.register("orders", OrderViewSet)

urlpatterns = [
    path("", dashboard_page, name="dashboard"),
    path("menu/", menu_page, name="menu"),
    path("orders/", orders_page, name="orders"),
    path("orders/add/", add_order_page, name="add_order"),
    path("api/", include(router.urls)),
]
