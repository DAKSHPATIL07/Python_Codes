# Initial database schema for Student.
import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("roll_no", models.PositiveIntegerField(unique=True)),
                ("name", models.CharField(max_length=100)),
                ("standard", models.CharField(help_text="Example: 10th, 12th, FYBSc", max_length=30)),
                ("marks", models.DecimalField(decimal_places=2, max_digits=5, validators=[
                    django.core.validators.MinValueValidator(0),
                    django.core.validators.MaxValueValidator(100),
                ])),
            ],
            options={"ordering": ["roll_no"]},
        ),
    ]
