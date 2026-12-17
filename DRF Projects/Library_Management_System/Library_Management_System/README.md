# Library Management System
## Django REST Framework + MySQL

A beginner-friendly REST API project for managing books, library members, and book issue/return records.

### Features
- Create, view, update, and delete books.
- Create, view, update, and delete library members.
- Issue a book to a member.
- Record a book return.
- View all issue records and individual records.
- Store application data in one MySQL database: `LibraryManagementDB`.

### Technology
- Python
- Django
- Django REST Framework
- MySQL
- PyMySQL

### Project structure
```text
Library_Management_System/
├── env/                         # Create this virtual environment locally
├── LibraryProject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── LibraryAPI/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### 1. Create the virtual environment
Open PowerShell in the `Library_Management_System` folder:

```powershell
py -m venv env
```

### 2. Install packages
```powershell
.\env\Scripts\python.exe -m pip install --upgrade pip
.\env\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Create the MySQL database
In MySQL Workbench, run:

```sql
CREATE DATABASE IF NOT EXISTS LibraryManagementDB;
USE LibraryManagementDB;
SELECT DATABASE();
```

Django migrations will create the tables. This project is configured to use only `LibraryManagementDB`.

### 4. Set your MySQL password
In the same PowerShell window, run:

```powershell
$env:MYSQL_PASSWORD = Read-Host "Enter your MySQL root password"
```

Enter the password you use to sign in to MySQL. The password is not stored in this project.

### 5. Create database tables
```powershell
.\env\Scripts\python.exe manage.py check
.\env\Scripts\python.exe manage.py makemigrations
.\env\Scripts\python.exe manage.py migrate
```

### 6. Start the server
```powershell
.\env\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/api/` in your browser.

### API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/books/` | List books / add a book |
| GET, PUT, PATCH, DELETE | `/api/books/<id>/` | View, update, or delete a book |
| GET, POST | `/api/members/` | List members / add a member |
| GET, PUT, PATCH, DELETE | `/api/members/<id>/` | View, update, or delete a member |
| GET, POST | `/api/loans/` | List loans / issue a book |
| GET, PUT, PATCH, DELETE | `/api/loans/<id>/` | View, update, or delete a loan |
| POST | `/api/loans/<id>/return/` | Mark a loan as returned |

### Example JSON

Add a book at `POST /api/books/`:
```json
{
  "title": "The Alchemist",
  "author": "Paulo Coelho",
  "isbn": "9780061122415",
  "published_year": 1988,
  "total_copies": 4
}
```

Add a member at `POST /api/members/`:
```json
{
  "full_name": "Aarav Patil",
  "email": "aarav@example.com",
  "phone": "9876543210"
}
```

Issue a book at `POST /api/loans/`:
```json
{
  "book": 1,
  "member": 1
}
```

The issue endpoint checks that a copy is available. The return endpoint records the return date and makes the copy available again.

### MySQL Workbench verification
```sql
USE LibraryManagementDB;
SHOW TABLES;
SELECT * FROM LibraryAPI_book;
SELECT * FROM LibraryAPI_member;
SELECT * FROM LibraryAPI_loan;
```

### Notes
- IDs in API URLs are database record IDs; replace `<id>` with the actual ID.
- `PUT` updates the full record; `PATCH` updates selected fields.
- This is a local development project. Before production use, configure a secure Django secret key, `DEBUG=False`, appropriate `ALLOWED_HOSTS`, authentication, and permissions.
- Never publish your MySQL password or commit a `.env` file.
