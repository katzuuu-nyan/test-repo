# TaskFlow API

A small task-management REST API built with FastAPI. It is intended as a realistic test target for repository-analysis and AI-generated testing tools.

## Features
- Create, list, retrieve, update, and delete tasks
- Filter tasks by status and priority
- Search task titles and descriptions
- Paginate task listings
- Mark a task as completed
- Return task statistics

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Run checks
```bash
pytest -q
```

## API overview

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List, filter, search, and paginate tasks |
| GET | `/tasks/{task_id}` | Get one task |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| POST | `/tasks/{task_id}/complete` | Mark a task completed |
| GET | `/stats` | Task counts by status and priority |

## Task rules
- A task title is required and must contain 1–100 characters after trimming.
- Description is optional and limited to 500 characters.
- Priority is `low`, `medium`, or `high`.
- Status is `pending`, `in_progress`, or `completed`.
- New tasks start as `pending`.
- Listing supports `status`, `priority`, `q`, `skip`, and `limit`.
- `skip` must be non-negative; `limit` must be between 1 and 100.
- Missing task IDs should return HTTP 404.
- Invalid input should return HTTP 422.

## Notes
Data is stored in memory and resets when the server restarts. This keeps the sample easy to run without external services.
