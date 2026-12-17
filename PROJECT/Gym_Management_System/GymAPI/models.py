
from django.db import models


class GymMember(models.Model):

    # Member personal information
    member_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    gender = models.CharField(max_length=20)

    date_of_birth = models.DateField()

    # Membership information
    membership_type = models.CharField(max_length=50)

    start_date = models.DateField()
    end_date = models.DateField()

    monthly_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    # Trainer information
    trainer_name = models.CharField(max_length=150)

    status = models.CharField(max_length=30)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.member_name

    class Meta:
        ordering = ["-id"]

