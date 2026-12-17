
from rest_framework import serializers
from .models import Book


# Convert Book model data into JSON and validate incoming data
class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = "__all__"
