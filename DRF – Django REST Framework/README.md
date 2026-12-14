# Student Management System
### Django REST Framework (DRF) + MySQL

## 1. Project Overview

The Student Management System is a REST API-based web application developed using **Python, Django REST Framework (DRF), and MySQL**.

This project allows users to perform CRUD operations (Create, Read, Update, and Delete) on student records through REST API endpoints.

The application uses MySQL as its database to store student information.

## 2. Technologies Used

- Python
- Django
- Django REST Framework (DRF)
- MySQL
- PyMySQL
- Visual Studio Code
- MySQL Workbench
- Virtual Environment

## 3. Project Features

- Add new student records.
- View all student records.
- View individual student details.
- Update complete student information.
- Update selected student information.
- Delete student records.
- Store student information in MySQL.
- Access APIs through the DRF Browsable API.

## 4. Student Information

The project uses a `Student` model with the following fields:

| Field | Data Type | Description |
|---|---|---|
| id | AutoField | Unique student ID |
| name | CharField | Student name |
| age | IntegerField | Student age |
| city | CharField | Student city |

## 5. Project Structure

```text
DRF – Django REST Framework/
│
├── env/
│
├── DRFProject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── MyAPI/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── README.md
```

## 6. Required Packages

Install the following packages:

```bash
pip install django
pip install djangorestframework
pip install pymysql
```

## 7. Database Configuration

This project uses MySQL as its database.

**Database Name:** `DRFDatabase`

**Host:** `localhost`

**Username:** `root`

**Port:** `3306`

Create the database using MySQL Workbench:

```sql
CREATE DATABASE DRFDatabase;

USE DRFDatabase;

SHOW TABLES;
```

Configure the MySQL connection in:

`DRFProject/settings.py`

Make sure your MySQL password is configured securely. Do not publish your actual database password in GitHub or this README file.

## 8. Database Migration

Run these commands from the project directory:

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

These commands create the required database tables.

## 9. Run the Project

Start the Django development server:

```bash
python manage.py runserver
```

Open the following URL in your browser:

http://127.0.0.1:8000/

## 10. API Endpoints

Base URL:

`http://127.0.0.1:8000/api/`

| HTTP Method | Endpoint | Operation |
|---|---|---|
| GET | `/api/students/` | Get all students |
| POST | `/api/students/` | Add a student |
| GET | `/api/students/1/` | Get student by ID |
| PUT | `/api/students/1/` | Update complete student |
| PATCH | `/api/students/1/` | Update selected fields |
| DELETE | `/api/students/1/` | Delete student |

## 11. API Testing

### A. Create Student (POST)

Endpoint:

`http://127.0.0.1:8000/api/students/`

JSON Request:

```json
{
    "name": "Daksh Patil",
    "age": 21,
    "city": "Mumbai"
}
```

### B. Read Students (GET)

Endpoint:

`http://127.0.0.1:8000/api/students/`

Displays all available student records.

### C. Update Student (PUT)

Endpoint:

`http://127.0.0.1:8000/api/students/1/`

JSON Request:

```json
{
    "name": "Daksh Patil",
    "age": 22,
    "city": "Pune"
}
```

PUT updates the complete student record.

### D. Partial Update (PATCH)

Endpoint:

`http://127.0.0.1:8000/api/students/1/`

JSON Request:

```json
{
    "city": "Delhi"
}
```

PATCH updates only the selected field.

### E. Delete Student (DELETE)

Endpoint:

`http://127.0.0.1:8000/api/students/1/`

Deletes the student record with ID 1.

## 12. Verify Data in MySQL Workbench

Run the following SQL commands:

```sql
USE DRFDatabase;

SHOW TABLES;

SELECT * FROM MyAPI_student;
```

The student records created through the API can be viewed in MySQL Workbench.

## 13. Important Django REST Framework Concepts

| Concept | Purpose |
|---|---|
| Models | Define database structure |
| Serializers | Convert model data into JSON and validate incoming data |
| Views | Handle API requests and responses |
| URLs | Define API endpoints |
| Migrations | Create and update database tables |
| REST API | Allows applications to communicate using HTTP methods |
| CRUD | Create, Read, Update, Delete operations |

## 14. Conclusion

This project demonstrates how to develop a REST API using Django REST Framework and connect it to a MySQL database.

It provides practical experience with models, serializers, API views, URL routing, database migrations, and CRUD operations.

**Project Name:** Student Management System

**Framework:** Django REST Framework

**Database:** MySQL

**Language:** Python

