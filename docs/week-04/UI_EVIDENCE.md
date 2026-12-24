# Week 04 - Full-Stack UI Evidence

## Run Instructions
1. Activate virtual environment: `.\.venv\Scripts\Activate.ps1`
2. Install dependencies: `pip install -r requirements.txt`
3. Start server: `uvicorn backend.main:app --reload`
4. Open browser: `http://127.0.0.1:8000/`

## Verified Flows Checklist
- [x] Installed `python-multipart` and started FastAPI + Jinja2 UI on `http://127.0.0.1:8000/`.
- [x] Created issue #1 (`login`) via `/issues/new` and verified redirect to detail view.
- [ ] Edit & status update verified after browser refresh.
- [ ] Search (`q`) and filter (`status` / `priority`) verified on `/`.
- [ ] Invalid title (`< 3` chars) validation error verified.
- [ ] Screenshots saved for submission.
