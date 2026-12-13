from django.contrib import admin
from .models import Department, Employee

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "dept_name")
    search_fields = ("dept_name",)


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "emp_name", "emp_salary", "emp_experience", "department")
    list_filter = ("department",)
    search_fields = ("emp_name",)
