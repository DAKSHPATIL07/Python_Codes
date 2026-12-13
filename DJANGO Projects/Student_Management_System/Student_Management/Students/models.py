from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Student(models.Model):
    roll_no = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=100)
    standard = models.CharField(max_length=30, help_text="Example: 10th, 12th, FYBSc")
    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ["roll_no"]

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
