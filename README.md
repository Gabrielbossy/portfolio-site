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
python manage.py migrate
python manage.py runserver
```

Visit <http://127.0.0.1:8000/> in your browser. Stop the server with `Ctrl+C`.

## Editing projects

Project cards are written in `pages/templates/pages/projects.html`. Edit a card's heading and description there, or copy a card to add another project.
