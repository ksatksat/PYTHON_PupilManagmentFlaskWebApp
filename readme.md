# ClassRoll — Pupil Management System

A full-stack CRUD app built with Python Flask, SQLite, HTML, CSS, and JavaScript.

## Setup & Run

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**
   ```bash
   python app.py
   ```

3. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## Project Structure

```
├── app.py              # Flask backend + REST API
├── requirements.txt    # Python dependencies
├── pupils.db           # SQLite database (auto-created on first run)
└── templates/
    └── index.html      # Frontend (HTML + CSS + JS)
```

## API Endpoints

| Method | Endpoint             | Description         |
|--------|----------------------|---------------------|
| GET    | /api/pupils          | List all pupils     |
| POST   | /api/pupils          | Create a new pupil  |
| GET    | /api/pupils/<id>     | Get a single pupil  |
| PUT    | /api/pupils/<id>     | Update a pupil      |
| DELETE | /api/pupils/<id>     | Delete a pupil      |