# Student Management System

A beginner-friendly Django project to manage student records.

## Features
- Add, view, edit and delete students
- Search students by name or roll number
- Student detail page
- Form validation
- Django admin
- SQLite database

## Run in Windows PowerShell

Open this folder in VS Code (the folder containing `manage.py`), then run:

```powershell
py -m venv env
.\env\Scripts\python.exe -m pip install -r requirements.txt
.\env\Scripts\python.exe manage.py migrate
.\env\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/

Optional admin account:

```powershell
.\env\Scripts\python.exe manage.py createsuperuser
```

Admin page: http://127.0.0.1:8000/admin/

The project uses SQLite by default. Its database file is `db.sqlite3`.
