# Task Application

Django REST Framework project for the AirTribe Python C24 course.

## Requirements

- Python 3.12+
- pip

## Setup

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET, POST | `/api/my-api/` | Sample API that returns a hello message |
| — | `/admin/` | Django admin |

## Project structure

```
task_application/
├── config/           # Django project settings and URLs
│   ├── apis.py       # API views
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## Dependencies

- Django
- djangorestframework
