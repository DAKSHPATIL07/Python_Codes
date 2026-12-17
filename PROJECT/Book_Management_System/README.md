# Book Management System

A Django project that exposes a REST API for creating, viewing, updating, and deleting book records. The API is built with Django REST Framework and stores records in MySQL.

## Features

- Book catalog dashboard at `/` that loads and displays books from the API.
- Book CRUD API with Django REST Framework's browsable interface.
- Django admin registration for managing books.
- MySQL database configuration loaded from environment variables or a local `.env` file.

## Technology

- Python
- Django 6.1
- Django REST Framework 3.18
- MySQL, using PyMySQL
- `python-dotenv` for optional `.env` configuration

## Project layout

```text
Book_Management_System/
├── BookAPI/
│   ├── migrations/       # Database schema migrations
│   ├── models.py         # Book model
│   ├── serializers.py    # Book API serialization and validation
│   ├── urls.py           # API routes
│   └── views.py          # Book CRUD viewset
├── BookManagement/
│   ├── settings.py       # Django and database settings
│   └── urls.py           # Site, admin, and API routes
├── templates/
│   └── book_dashboard.html  # Homepage catalog dashboard
├── manage.py
└── README.md
```

## Setup

Use a Python version compatible with the Django version installed for the project. The following commands are for Windows PowerShell.

1. Create and activate a virtual environment:

   ```powershell
   py -m venv env
   .\env\Scripts\Activate.ps1
   ```

2. Install the project dependencies:

   ```powershell
   python -m pip install Django djangorestframework python-dotenv PyMySQL
   ```

3. Create a MySQL database, then configure the connection. Create a `.env` file in the project root:

   ```dotenv
   DJANGO_SECRET_KEY=replace-with-a-private-random-value
   MYSQL_DATABASE=your_database_name
   MYSQL_USER=your_mysql_user
   MYSQL_PASSWORD=your_mysql_password
   MYSQL_HOST=localhost
   MYSQL_PORT=3306
   ```

   `MYSQL_HOST` and `MYSQL_PORT` default to `localhost` and `3306`. Keep `.env` private and do not commit real credentials.

4. Create the database tables and, optionally, an admin account:

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Start the development server:

   ```powershell
   python manage.py runserver
   ```

The server is available at `http://127.0.0.1:8000/`.

## URLs

| URL | Purpose |
| --- | --- |
| `/api/books/` | List books or create a book |
| `/api/books/{id}/` | Retrieve, update, or delete one book |
| `/admin/` | Django administration |
| `/` | Book catalog dashboard |

The dashboard fetches the catalog from `/api/books/` and links to the API and admin. Django REST Framework provides a browsable interface when the API URLs are opened in a web browser. The API currently permits unauthenticated access.

## API usage

### List books

```http
GET /api/books/
```

### Create a book

```http
POST /api/books/
Content-Type: application/json
```

```json
{
  "title": "Example Book",
  "author": "A. Writer",
  "isbn": "9780000000001",
  "category": "Fiction",
  "publisher": "Example Press",
  "published_date": "2024-01-15",
  "price": "19.99",
  "quantity": 3,
  "description": "An example book record."
}
```

`isbn` must be unique. `quantity` defaults to `1`, and `description` may be blank.

### Retrieve, update, or delete a book

```http
GET    /api/books/{id}/
PUT    /api/books/{id}/
PATCH  /api/books/{id}/
DELETE /api/books/{id}/
```

## Book fields

| Field | Type | Notes |
| --- | --- | --- |
| `id` | Integer | Automatically generated primary key |
| `title` | String | Maximum 200 characters |
| `author` | String | Maximum 150 characters |
| `isbn` | String | Maximum 20 characters; unique |
| `category` | String | Maximum 100 characters |
| `publisher` | String | Maximum 150 characters |
| `published_date` | Date | Use `YYYY-MM-DD` |
| `price` | Decimal | Up to 10 digits, with 2 decimal places |
| `quantity` | Integer | Non-negative; defaults to `1` |
| `description` | String | May be blank |
| `created_at` | Date/time | Set automatically when the record is created |

## Development checks

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

`DEBUG` is enabled in the current settings and the API allows public access. Review both settings before deploying this project.
