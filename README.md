# Django Parking Tracker

A Django parking ticket logger with function-based views and a history page backed by SQLite.

## Overview

Users submit parking tickets through a form on the home page. Each ticket records the location and a timestamp that is automatically set on save. The results page shows the complete history of all submitted tickets. All view logic is handled by function-based views, and a single `Ticket` model stores everything in SQLite.

## Requirements

- Python 3.10+
- Django 5.0

## Project Structure

```
project-3-django-parking-tracker/
├── manage.py
├── pyproject.toml
├── poetry.lock
├── .gitignore
├── README.md
├── templates/
│   ├── home.html           # Ticket submission form
│   └── results.html        # Full ticket history
└── django_project/
    ├── __init__.py
    ├── asgi.py
    ├── models.py           # Ticket model
    ├── settings.py
    ├── urls.py
    ├── views.py            # home() and results() FBVs
    ├── wsgi.py
    └── migrations/
        ├── __init__.py
        └── 0001_initial.py
```

## Usage

```bash
poetry install
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000` in a browser.

## Key Files

| File | What it does |
|------|--------------|
| `manage.py` | Django project entry point |
| `django_project/models.py` | `Ticket` model — timestamp (auto) and location |
| `django_project/views.py` | `home()` handles submission; `results()` lists all tickets |
| `django_project/urls.py` | Routes `/` and `/results/` |
| `templates/home.html` | Ticket submission form |
| `templates/results.html` | Displays full ticket history |

## Author

Biswajeet Sahoo

## License

MIT License
