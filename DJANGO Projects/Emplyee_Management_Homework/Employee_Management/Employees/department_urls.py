from django.urls import path
from .department_views import (
    DepartmentCreateView,
    DepartmentDeleteView,
    DepartmentListView,
    DepartmentUpdateView,
)

urlpatterns = [
    path("", DepartmentListView.as_view(), name="department_list"),
    path("add/", DepartmentCreateView.as_view(), name="department_add"),
    path("<int:pk>/edit/", DepartmentUpdateView.as_view(), name="department_edit"),
    path("<int:pk>/delete/", DepartmentDeleteView.as_view(), name="department_delete"),
]
