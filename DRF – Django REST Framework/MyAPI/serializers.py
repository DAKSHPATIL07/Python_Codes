from rest_framework import serializers
from .models import Student

# Student Serializer
class StudentSerializer(serializers.ModelSerializer):

    class Meta:

        # Connect serializer with Student Model
        model = Student

        # Include all model fields
        fields = '__all__'

        