# FastAPI User & Files API

A simple, fast FastAPI backend that provides **user CRUD operations** and lets
users **upload/download files** to a local `uploads/` folder. Built with
[`uv`](https://github.com/astral-sh/uv) for dependency management and `uvicorn`
as the ASGI server.

## Features

- Full CRUD for users (`create`, `read`, `list`, `update`, `delete`)
- Local file upload & download with extension/size validation
- SQLite database (easy to swap for Postgres/MySQL)
- Clean, layered structure: `core`, `models`, `schemas`, `crud`, `routers`, `utils`
- Interactive docs at `/docs`

## Project Structure

```
testingone/
├── app/
│   ├── core/            # config + database engine/session
│   │   ├── config.py
│   │   └── database.py
│   ├── models/          # SQLAlchemy ORM models
│   │   └── user.py
│   ├── schemas/         # Pydantic request/response models
│   │   └── user.py
│   ├── crud/            # Database access layer
│   │   └── user.py
│   ├── routers/         # API route handlers
│   │   ├── users.py
│   │   └── files.py
│   ├── utils/           # Helpers (file handling)
│   │   └── files.py
│   └── main.py          # App factory + entrypoint
├── uploads/             # Uploaded files land here
├── pyproject.toml
└── README.md
```

## Requirements

- Python >= 3.10
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/) installed

## Setup & Run

```bash
# 1. Install uv (if needed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Create venv & install dependencies
uv sync

# 3. Run the development server
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000` and interactive docs at
`http://localhost:8000/docs`.

## API Reference

### Users (`/users`)

| Method | Path         | Description              |
|--------|--------------|--------------------------|
| POST   | `/users`     | Create a user            |
| GET    | `/users`     | List users (`skip`,`limit`) |
| GET    | `/users/{id}`| Get a user by id         |
| PUT    | `/users/{id}`| Update a user            |
| DELETE | `/users/{id}`| Delete a user            |

**Create user** example:

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","age":30}'
```

### Files (`/files`)

| Method | Path                | Description              |
|--------|---------------------|--------------------------|
| POST   | `/files/upload`     | Upload a file (multipart) |
| GET    | `/files/{filename}` | Download a file          |

**Upload** example:

```bash
curl -X POST http://localhost:8000/files/upload \
  -F "file=@/path/to/document.pdf"
```

Uploaded files are stored in `uploads/` with a UUID-based name. Allowed
extensions and max size are configurable in `app/core/config.py`.

## Configuration

Override defaults via environment variables (or a `.env` file):

| Variable           | Default                       |
|--------------------|-------------------------------|
| `DATABASE_URL`     | `sqlite:///./app.db`          |
| `MAX_UPLOAD_MB`    | `10`                          |
| `ALLOWED_EXTENSIONS` | common docs/images/archive |

## Notes

- The database file (`app.db`) and uploaded files are git-ignored.
- For production, disable CORS `*` and use a real database/secret config.
