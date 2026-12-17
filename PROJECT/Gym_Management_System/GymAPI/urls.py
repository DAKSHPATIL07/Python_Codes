
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GymMemberViewSet


# Create API router
router = DefaultRouter()

# Register gym member API
router.register(
    r"members",
    GymMemberViewSet,
    basename="gymmember"
)


urlpatterns = [
    path("", include(router.urls)),
]
