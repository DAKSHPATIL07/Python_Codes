
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


# Main website homepage
def home(request):
    return render(request, "book_dashboard.html")


urlpatterns = [

    # Homepage
    path("", home, name="home"),

    # Django Admin
    path("admin/", admin.site.urls),

    # Book Management API
    path("api/", include("BookAPI.urls")),

]

