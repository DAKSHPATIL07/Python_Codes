
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import BookViewSet


# Create API router
router = DefaultRouter()

# Register Book API
router.register("books", BookViewSet, basename="book")


# API URL patterns
urlpatterns = [
    path("", include(router.urls)),
]

