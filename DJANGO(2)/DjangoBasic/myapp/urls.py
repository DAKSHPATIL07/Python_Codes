
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    # Django Administration Portal URL
    path('admin/', admin.site.urls),

    # Include all URLs from myapp
    path('', include('myapp.urls')),
]
