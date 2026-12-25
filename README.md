# DevInsight AI Lite — Issue Processing Utility

A lightweight Python utility for validating, indexing, searching, sorting, and summarizing issue records.

## Project Structure
- `source/models.py`: Defines `Issue` and allowed priority/status sets.
- `source/processor.py`: Handles validation, ID indexing, searching, sorting, and summary stats.
- `source/main.py`: Runs a demo workflow with valid, invalid, boundary, and empty inputs.
- `issues.json`: Sample issue records in JSON format.

## How to Run
From the project root directory with your virtual environment active:

```bash
python -m source.main
---

## Week 03 - Backend & Database (FastAPI + SQLAlchemy + SQLite)
- Student: Sarah Abu-Nadi (sarahabunadi)
- Supervisor / Reviewer: GhostReaperXX
- Backend Source: backend/ (database.py, models.py, schemas.py, crud.py, main.py)
- Dependencies: requirements.txt
- API & Persistence Evidence: docs/week-03/API_EVIDENCE.md

### Run Backend
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

## Known limits
- Access tokens are not revoked on logout.
- Login endpoints do not yet enforce rate limiting.
- Public registration always assigns the `member` role; admin privileges are not self-service.
