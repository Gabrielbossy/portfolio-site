# Gabriel Otieno | Portfolio

A simple Django portfolio site with Home, About, Projects, and Contact pages.

## Requirements

- Python 3.12 or newer
- pip

## Run locally

Open a terminal in the project folder and create a virtual environment:

```powershell
py -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project packages, prepare the database, and start the development server:

```powershell
python -m pip install -r requirements.txt
python manage.py makemigrations pages
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit <http://127.0.0.1:8000/> in your browser. Stop the server with `Ctrl+C`.

Log in at <http://127.0.0.1:8000/admin/> to add and manage projects. The `Project` form includes title, description, tech stack, optional links and image, creation time, and a featured checkbox.

## Editing projects

Project cards are loaded from the database and managed in Django admin.

## PythonAnywhere

Set `SECRET_KEY`, `DEBUG=False`, and `ALLOWED_HOSTS` to your actual PythonAnywhere domain in the WSGI configuration before the Django application loads. Run `python manage.py collectstatic`, then map `/static/` to the project's `staticfiles` directory in the PythonAnywhere Web tab.
