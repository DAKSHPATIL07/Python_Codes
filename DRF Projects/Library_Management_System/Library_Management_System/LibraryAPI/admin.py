from django.contrib import admin
from .models import Book, Loan, Member

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "isbn", "total_copies")
    search_fields = ("title", "author", "isbn")


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone")
    search_fields = ("full_name", "email")


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("id", "book", "member", "issued_at", "returned_at")
    list_filter = ("issued_at", "returned_at")
