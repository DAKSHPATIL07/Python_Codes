from django.db import models
from django.core.validators import MinValueValidator

class Department(models.Model):
    dept_name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["dept_name"]

    def __str__(self):
        return self.dept_name


class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    emp_experience = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="employees",
    )

    class Meta:
        ordering = ["emp_name"]

    def __str__(self):
        return self.emp_name
