# Hospital Management Portal

A simple Flask-based hospital management portal for handling patient appointments and role-based dashboards. The application uses SQLite for data storage and provides separate views for administrators, doctors, and patients.

## Features

- **Admin dashboard:** View doctors, patients, and appointments; edit doctor details; remove users.
- **Doctor dashboard:** View appointments, update appointment status, and add notes.
- **Patient dashboard:** Browse doctors, book appointments, cancel appointments, and view appointment history.
- **Role-based access:** Separate dashboards and actions for admins, doctors, and patients.
- **SQLite database:** Created automatically when the application starts, with sample accounts for testing.

## Tech stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML and CSS

## Getting started

### Requirements

- Python 3.8 or later
- `pip`

### Install and run

From the repository root:

```bash
cd mad-1_hms_project
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and start the application:

```bash
pip install -r requirements.txt
python app.py
```

Open the local URL shown in the terminal (typically <http://127.0.0.1:5000>).

The SQLite database is initialized automatically in the `instance` directory.

## Demo accounts

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Doctor | `doc1` | `doc123` |
| Patient | `pt1` | `pt123` |

These accounts are intended for local demonstration only. Change or remove them before deploying the application.

## Project structure

```text
mad-1_hms_project/
├── app.py              # Flask application setup and startup
├── controller.py       # Routes and application logic
├── models.py           # SQLAlchemy models and database initialization
├── requirements.txt    # Python dependencies
├── static/              # Static assets
└── templates/           # HTML templates
```
