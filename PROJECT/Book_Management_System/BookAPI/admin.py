
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "author",
        "isbn",
        "category",
        "price",
        "quantity",
    )

    search_fields = ("title", "author", "isbn")

    list_filter = ("category", "publisher")

