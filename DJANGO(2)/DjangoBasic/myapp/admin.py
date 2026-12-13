
from django.contrib import admin
from .models import Member

# Register Member model in Django Administration Portal
@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):

    # Display these fields in the admin table
    list_display = ('id', 'first_name', 'last_name')

    # Enable searching by first name and last name
    search_fields = ('first_name', 'last_name')
