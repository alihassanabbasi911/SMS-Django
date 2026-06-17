# School Management System

A Django-based web application for managing school operations, including student information, courses, staff, and administrative functions.

## Features

- Student Management
- Staff Management
- Course Management
- Academic Records
- Attendance Tracking
- Grades and Results
- Administrative Dashboard
- User Authentication and Authorization

## Requirements

- Python 3.8+
- Django 3.0+
- SQLite3 (default database)
- pip (Python package manager)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd schoolmanagementsystem
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**On Windows:**

```bash
venv\Scripts\activate
```

**On macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install Django:

```bash
pip install django
```

## Running the Project

### 1. Apply Database Migrations

```bash
python manage.py migrate
```

### 2. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account with username, email, and password.

### 3. Start the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### 4. Access the Admin Panel

Navigate to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials.

## Project Structure

```
schoolmanagementsystem/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── media/                   # User-uploaded files
├── schoolmanagementsystem/  # Main project settings
│   ├── settings.py         # Project settings
│   ├── urls.py             # URL routing
│   ├── wsgi.py             # WSGI configuration
│   └── asgi.py             # ASGI configuration
└── [app folders]/           # Individual Django applications
```

## Common Commands

### Create a New App

```bash
python manage.py startapp <app_name>
```

### Make Database Migrations

```bash
python manage.py makemigrations
```

### Apply Migrations

```bash
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Collect Static Files

```bash
python manage.py collectstatic
```

### Run Tests

```bash
python manage.py test
```

### Open Django Shell

```bash
python manage.py shell
```

## Configuration

Edit `schoolmanagementsystem/settings.py` to configure:

- Database settings
- Installed apps
- Static files and media directories
- Email settings
- Security settings

## Database

The project uses SQLite by default. To use a different database (PostgreSQL, MySQL, etc.), update the `DATABASES` setting in `settings.py` and install the appropriate database driver.

## Static Files and Media

- **Static Files**: CSS, JavaScript, images (collected via `collectstatic`)
- **Media Files**: User-uploaded files stored in the `media/` directory

## Troubleshooting

### Port Already in Use

If port 8000 is already in use, run:

```bash
python manage.py runserver 8080
```

### Database Lock Issues

Delete `db.sqlite3` and run migrations again:

```bash
rm db.sqlite3
python manage.py migrate
```

### Missing Dependencies

Reinstall dependencies:

```bash
pip install --upgrade -r requirements.txt
```

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or contributions, please reach out to the development team or create an issue in the repository.

## Deployment

For production deployment, refer to the [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/) and configure:

- Debug mode to False
- Allowed hosts
- Static files serving
- Database settings
- Email configuration
- HTTPS/SSL
- Secret key management

---

**Last Updated**: 2026-06-17
