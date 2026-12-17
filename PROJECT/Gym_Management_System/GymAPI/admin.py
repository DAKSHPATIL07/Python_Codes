
from django.contrib import admin
from .models import GymMember


@admin.register(GymMember)
class GymMemberAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "member_name",
        "email",
        "phone",
        "membership_type",
        "trainer_name",
        "status",
    )

    search_fields = (
        "member_name",
        "email",
        "phone",
    )

    list_filter = (
        "membership_type",
        "status",
        "gender",
    )

