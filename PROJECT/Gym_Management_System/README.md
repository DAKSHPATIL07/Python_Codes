# Gym Management Project

A Django and Django REST Framework application for managing gym members. It includes a browser dashboard, member CRUD API, and Django admin. The application connects to MySQL through PyMySQL, which is configured as Django's MySQL driver in `GymManagement/__init__.py`.

## Requirements

- Python 3.12 or newer
- MySQL Server
- MySQL Workbench (recommended for running the supplied SQL script)

## Setup on Windows

1. Open a terminal in the project folder and create/activate the virtual environment:

   ```powershell
   py -m venv env
   .\env\Scripts\Activate.ps1
   ```

2. Install the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Start MySQL Server, open MySQL Workbench, and run the supplied SQL script:

   ```text
   C:\Users\Daksh\Desktop\CODE\SQL CODES\Gym Management Project.sql
   ```

   The script creates the `GymManagementDB` database, the `GymAPI_gymmember` table, and ten sample members.

4. Create or update a `.env` file in the project root with the connection details for your MySQL server:

   ```dotenv
   DB_ENGINE=django.db.backends.mysql
   DB_NAME=GymManagementDB
   DB_USER=root
   DB_PASSWORD=your_mysql_password
   DB_HOST=127.0.0.1
   DB_PORT=3306
   ```

   Use the same MySQL username and password as your MySQL Workbench connection. If you use a different MySQL account, update `DB_USER` and `DB_PASSWORD` accordingly. The `.env` file is local configuration; never commit real credentials. The application also accepts `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, and `MYSQL_PORT` as alternatives to the corresponding `DB_*` values.

5. Verify the database connection, then apply Django's migrations:

   ```powershell
   python manage.py check --database default
   python manage.py migrate --fake-initial
   ```

   The supplied SQL script creates the `GymAPI_gymmember` table before Django runs. `--fake-initial` lets Django record that initial migration as applied while creating the remaining Django tables. The connection check must succeed before migrating.

6. Start the development server:

   ```powershell
   python manage.py runserver
   ```

   Open the dashboard at [http://127.0.0.1:8000/](http://127.0.0.1:8000/), the member API at [http://127.0.0.1:8000/api/members/](http://127.0.0.1:8000/api/members/), or Django admin at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

## Verify the MySQL data

In MySQL Workbench, select `GymManagementDB` and run:

```sql
USE GymManagementDB;
SHOW TABLES;
SELECT * FROM GymAPI_gymmember;
DESCRIBE GymAPI_gymmember;
```

The dashboard and REST API use the same MySQL database configured in `.env`. Each member's email address must be unique.

### Troubleshooting database connection

- `Access denied for user` means the MySQL username/password in `.env` do not match an account allowed to connect to the server. Use the credentials for your MySQL Workbench connection.
- `Connection() got an unexpected keyword argument 'charset'` means Django is using SQLite while MySQL connection options are configured. Set `DB_ENGINE=django.db.backends.mysql` and `DB_NAME=GymManagementDB`.

## API endpoints

- `GET /api/members/` - list members
- `POST /api/members/` - add a member
- `GET /api/members/{id}/` - retrieve a member
- `PUT` or `PATCH /api/members/{id}/` - update a member
- `DELETE /api/members/{id}/` - delete a member

For local development, the member API is open without authentication. Add authentication and appropriate permissions before deploying this application publicly.

## Deploy on Vercel

Vercel detects this Django project from `manage.py`, serves the collected static files from `STATIC_ROOT`, and uses the deployment hostname automatically. Add these environment variables to the Vercel project before deploying:

- `DJANGO_SECRET_KEY` - a private, randomly generated Django secret key
- `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` - credentials for a MySQL database reachable from Vercel
- `ALLOWED_HOSTS` - optional comma-separated hostnames for any custom domains

`DEBUG` is disabled automatically on Vercel. The database must be hosted separately; the local MySQL server and local SQLite file are not available to a Vercel deployment.

## Tests

```powershell
python manage.py test GymAPI
```
