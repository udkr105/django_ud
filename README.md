# Employee Project

A small Django project demonstrating an `employees` application, function-based and class-based views, URL routing, JSON responses, and templates.

## Requirements

- Python 3.12 or newer
- Django

## Setup

From the project directory, create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows, use:

```powershell
py -m venv venv
venv\Scripts\activate
```

Install Django and initialize the local database:

```bash
python -m pip install django
python manage.py migrate
```

## Run the application

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Stop the development server with `Ctrl+C`.

## Example routes

| URL | Example |
| --- | --- |
| `/` | Function-based welcome view |
| `/welcome/` | Class-based welcome view |
| `/employee/101/` | Path parameter example |
| `/search/?name=Rahul&department=HR` | Query parameter example |
| `/employee-details/` | JSON response for one employee |
| `/employees/` | JSON response for multiple employees |
| `/home/` | HTML template |
| `/profile/` | Template rendered with employee data |
| `/admin/` | Django administration |

The project uses a local SQLite database. The database file is intentionally excluded from version control; run `python manage.py migrate` to create it locally.
