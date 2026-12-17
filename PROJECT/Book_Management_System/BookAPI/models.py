
from django.db import models


# Book database table
class Book(models.Model):

    title = models.CharField(max_length=200)

    author = models.CharField(max_length=150)

    isbn = models.CharField(max_length=20, unique=True)

    category = models.CharField(max_length=100)

    publisher = models.CharField(max_length=150)

    published_date = models.DateField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    quantity = models.PositiveIntegerField(default=1)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

