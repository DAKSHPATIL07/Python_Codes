# Initial schema from the supplied project.
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Department",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("dept_name", models.CharField(max_length=100)),
            ],
        ),
        migrations.CreateModel(
            name="Employee",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("emp_name", models.CharField(max_length=100)),
                ("emp_salary", models.DecimalField(decimal_places=2, max_digits=10)),
                ("emp_experience", models.IntegerField()),
                ("department", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="Employees.department")),
            ],
        ),
    ]
