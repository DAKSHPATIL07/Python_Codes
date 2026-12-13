# Employee Management System

A Django application for managing departments and employees.

## Features
- Employee: list, search, view details, add, edit, delete
- Department: list, add, edit, delete
- Django admin
- Form validation and success/error messages
- SQLite database (the original `db.sqlite3` is included)

## Run on Windows (PowerShell)

```powershell
# Open this folder in VS Code terminal first
py -m venv env
.\env\Scripts\python.exe -m pip install -r requirements.txt
.\env\Scripts\python.exe manage.py migrate
.\env\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/

## Optional: create an admin login

```powershell
.\env\Scripts\python.exe manage.py createsuperuser
```

Then open http://127.0.0.1:8000/admin/

## Database
The project uses SQLite by default. The database file is `db.sqlite3`.
To start with a fresh database, stop the server, back up/delete `db.sqlite3`,
then run `manage.py migrate` again.
