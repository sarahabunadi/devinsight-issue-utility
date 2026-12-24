# Week 03 - API Evidence & Persistence Verification

## Architecture & Persistence Notes
- Database engine: SQLite (`devinsight.db`) configured in `backend/database.py` via `DATABASE_URL` with per-request `SessionLocal` dependency (`get_db`).
- Storage model (`backend/models.py`): `Issue` SQLAlchemy table with primary key, constraints, and UTC timestamps.
- Request/response schemas (`backend/schemas.py`): `IssueCreate`, `IssueUpdate`, and `IssueResponse` separating client-controlled fields from server-managed fields (`id`, `status`, `created_at`, `updated_at`).
- Data access layer (`backend/crud.py`): `create_issue`, `list_issues`, `get_issue`, `update_issue`, and `delete_issue` with `commit` and `rollback` on `SQLAlchemyError`.

## Setup & Run
1. Activate virtual environment:
   `.\.venv\Scripts\Activate.ps1`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Start FastAPI server:
   `uvicorn backend.main:app --reload`
4. Open interactive API docs:
   `http://127.0.0.1:8000/docs`

## Expected Endpoints & Verification Checklist
- `GET /health` -> `200 OK`
- `POST /issues` -> `201 Created`
- `GET /issues` -> `200 OK`
- `GET /issues/{issue_id}` -> `200 OK` (or `404 Not Found` for unknown ID)
- `PATCH /issues/{issue_id}` -> `200 OK` (or `404 Not Found`)
- `DELETE /issues/{issue_id}` -> `204 No Content` (or `404 Not Found`)
- Invalid payload validation -> `422 Unprocessable Entity`
- Persistence check: create record -> restart `uvicorn` -> confirm record remains in SQLite.
