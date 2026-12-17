
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


# Keep the Django entry point on the same dashboard used by Live Server.
def home(request):
    return redirect("/static/HTML/index.html")


urlpatterns = [
    # Main Employee Management System page
    path("", home, name="home"),

    # Django administration
    path("admin/", admin.site.urls),

    # Employee REST API
    path("api/", include("EmployeeAPI.urls")),
]

