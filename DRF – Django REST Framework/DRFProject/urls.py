
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    # Django Admin Panel
    path('admin/', admin.site.urls),

    # Connect MyAPI application URLs
    path('api/', include('MyAPI.urls')),

]

