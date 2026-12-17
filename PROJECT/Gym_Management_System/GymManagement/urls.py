
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


# Dashboard homepage
def dashboard(request):
    return render(request, "gym_dashboard.html")


urlpatterns = [

    # Django administration
    path("admin/", admin.site.urls),

    # Gym dashboard
    path("", dashboard, name="dashboard"),

    # Gym REST API
    path("api/", include("GymAPI.urls")),
]

