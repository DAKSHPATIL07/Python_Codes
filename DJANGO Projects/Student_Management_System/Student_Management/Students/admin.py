from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "name", "standard", "marks")
    search_fields = ("name", "roll_no")
    list_filter = ("standard",)
    ordering = ("roll_no",)
