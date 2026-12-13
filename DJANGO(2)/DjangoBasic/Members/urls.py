
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    # Django Administration Portal
    path('admin/', admin.site.urls),

    # Home application URL
    path('', include('myapp.urls')),

    # Hello World page
    path('hello/', include('myapp.urls')),
]
