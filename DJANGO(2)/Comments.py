
# # ============================================================
# #             COMPLETE DJANGO PROJECT
# # ============================================================
# # Project Name      : DjangoBasic
# # Application Name  : myapp
# # Inner Project     : Members
# # Database          : SQLite
# # Framework         : Django
# # ============================================================


# # ============================================================
# # PART 1: DJANGO PROJECT SETUP (POWERSHELL)
# # ============================================================

# # 1. Navigate to the main DJANGO(2) folder
# cd "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)"


# # 2. Create a virtual environment named env
# # It keeps Python packages separate for this project.
# py -m venv env


# # 3. Install Django inside the virtual environment
# .\env\Scripts\python.exe -m pip install django


# # 4. Check the installed Django version
# .\env\Scripts\python.exe -m django --version


# # 5. Create a new Django project named DjangoBasic
# .\env\Scripts\python.exe -m django startproject DjangoBasic


# # 6. Enter the Django project folder
# cd DjangoBasic


# # 7. Rename the inner Django project package to Members
# # This changes the inner project package name.
# Rename-Item DjangoBasic Members


# # 8. Create a new Django application named myapp
# ..\env\Scripts\python.exe manage.py startapp myapp


# # NOTE:
# # After renaming the inner folder, update the following:
# # manage.py       -> Members.settings
# # settings.py     -> Members.urls, Members.wsgi, Members.asgi
# # wsgi.py         -> Members.settings
# # asgi.py         -> Members.settings


# # ============================================================
# # PART 2: MANAGE.PY CONFIGURATION
# # FILE: DjangoBasic/manage.py
# # ============================================================

# import os
# import sys

# def main():
#     # Set the Django settings module
#     os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Members.settings')

#     # Import Django command execution function
#     from django.core.management import execute_from_command_line

#     # Execute the command entered in terminal
#     execute_from_command_line(sys.argv)

# if __name__ == '__main__':
#     main()


# # ============================================================
# # PART 3: MODEL CREATION
# # FILE: myapp/models.py
# # ============================================================

# from django.db import models

# # Create Member model
# # This model represents the Member table in the database.
# class Member(models.Model):

#     # Store first name with a maximum length of 255 characters
#     first_name = models.CharField(max_length=255)

#     # Store last name with a maximum length of 255 characters
#     last_name = models.CharField(max_length=255)

#     # Display the full name of each member
#     def __str__(self):
#         return self.first_name + " " + self.last_name


# # ============================================================
# # PART 4: APPLICATION VIEWS
# # FILE: myapp/views.py
# # ============================================================

# from django.http import HttpResponse

# def hello(request):

#     # Display Hello World in bold and larger font
#     # Display the welcome message in normal font
#     return HttpResponse("""
#         <h1>Hello World</h1>
#         <p>Welcome to my First Django Project</p>
#     """)


# # ============================================================
# # PART 5: APPLICATION URL CONFIGURATION
# # FILE: myapp/urls.py
# # ============================================================

# from django.urls import path
# from . import views

# urlpatterns = [

#     # URL for the Hello World page
#     path('hello/', views.hello, name='hello'),

# ]


# # ============================================================
# # PART 6: PROJECT URL CONFIGURATION
# # FILE: Members/urls.py
# # ============================================================

# from django.contrib import admin
# from django.urls import path, include

# urlpatterns = [

#     # Django Administration Portal URL
#     path('admin/', admin.site.urls),

#     # Include all URLs from myapp application
#     path('', include('myapp.urls')),

# ]


# # ============================================================
# # PART 7: ADMINISTRATION PORTAL CONFIGURATION
# # FILE: myapp/admin.py
# # ============================================================

# from django.contrib import admin
# from .models import Member

# # Register Member model in Django Administration Portal
# @admin.register(Member)
# class MemberAdmin(admin.ModelAdmin):

#     # Display these fields in the admin table
#     list_display = ('id', 'first_name', 'last_name')

#     # Enable searching by first name and last name
#     search_fields = ('first_name', 'last_name')


# # ============================================================
# # PART 8: SETTINGS.PY CONFIGURATION
# # FILE: Members/settings.py
# # ============================================================

# # Make sure these applications are present in INSTALLED_APPS:

# INSTALLED_APPS = [

#     # Django built-in administration application
#     'django.contrib.admin',

#     # Django authentication system
#     'django.contrib.auth',

#     # Django content type framework
#     'django.contrib.contenttypes',

#     # Django session management
#     'django.contrib.sessions',

#     # Django message framework
#     'django.contrib.messages',

#     # Django static files management
#     'django.contrib.staticfiles',

#     # Our custom Django application
#     'myapp',
# ]

# # Make sure the following settings are also configured:

# ROOT_URLCONF = 'Members.urls'

# WSGI_APPLICATION = 'Members.wsgi.application'

# ASGI_APPLICATION = 'Members.asgi.application'


# # ============================================================
# # PART 9: DATABASE MIGRATIONS (POWERSHELL)
# # ============================================================

# # 1. Navigate to Django project folder
# cd "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\DjangoBasic"


# # 2. Create migration for myapp
# # This detects changes in models.py and creates migration files.
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py makemigrations myapp


# # 3. Apply migrations to the database
# # This creates or updates the database tables.
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py migrate


# # ============================================================
# # PART 10: DJANGO SHELL OPERATIONS
# # ============================================================

# # 1. Open Django interactive shell
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py shell


# # The following commands are entered inside Django Shell:

# # 2. Import Member model
# from myapp.models import Member


# # 3. Get all members from the database
# Member.objects.all()


# # 4. Count the total number of members
# Member.objects.count()


# # 5. Store all member records in a variable
# members = Member.objects.all()


# # 6. Display first name and last name of all members
# for member in members:
#     print(member.first_name, member.last_name)


# # 7. Insert a sample member into the database
# Member.objects.create(
#     first_name="Rahul",
#     last_name="Patil"
# )


# # 8. Display all members again
# Member.objects.all()


# # ============================================================
# # PART 11: DJANGO ADMINISTRATION PORTAL
# # ============================================================

# # 1. Navigate to the Django project folder
# cd "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\DjangoBasic"


# # 2. Apply database migrations
# # This creates the required Django Admin and Authentication tables.
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py migrate


# # 3. Create a Superuser account
# # This creates an administrator username and password.
# # Enter your username, email and password when prompted.
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py createsuperuser


# # 4. Start the Django development server
# # This starts your local Django web application.
# & "C:\Users\Daksh\Desktop\CODE\PYTHON CODES\DJANGO(2)\env\Scripts\python.exe" manage.py runserver


# # 5. Open Django Administration Portal in your browser
# # URL: http://127.0.0.1:8000/admin/
# # Log in using your Superuser username and password.


# # ============================================================
# # PART 12: IMPORTANT DJANGO COMMANDS
# # ============================================================

# # Create migration files
# # python manage.py makemigrations myapp

# # Apply migrations
# # python manage.py migrate

# # Open Django Shell
# # python manage.py shell

# # Create administrator account
# # python manage.py createsuperuser

# # Start development server
# # python manage.py runserver


# # ============================================================
# # PART 13: PROJECT URLS
# # ============================================================

# # Hello World Page:
# # http://127.0.0.1:8000/hello/

# # Django Administration Portal:
# # http://127.0.0.1:8000/admin/


# # ============================================================
# #              END OF DJANGO PROJECT
# # ============================================================



# Documentation Has Finished.

