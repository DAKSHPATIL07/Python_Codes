from django.db import models

# Student Model
# This model creates a Student table in MySQL

class Student(models.Model):

    # Student Name
    name = models.CharField(max_length=100)

    # Student Age
    age = models.IntegerField()

    # Student City
    city = models.CharField(max_length=100)

    # Display student name in database records
    def __str__(self):
        return self.name

    