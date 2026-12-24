from pathlib import Path
from urllib.parse import quote
from fastapi import Depends, FastAPI, Form, HTTPException, Query, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from backend import crud
from backend.database import Base, engine, get_db
from backend.schemas import IssueCreate, IssueResponse, IssueUpdate, PriorityType, StatusType

Base.metadata.create_all(bind=engine)

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="DevInsight Issue Utility API",
    version="0.4.0",
    description="Persistent issue-management full-stack app built with FastAPI, SQLAlchemy, SQLite, and Jinja2.",
)

app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/health")
def health_check():
    return {"status": "ok"}


# --- UI Routes ---
@app.get("/", response_class=HTMLResponse)
def ui_issues_list(
    request: Request,
    q: str | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    priority: str | None = None,
    msg: str | None = None,
    msg_type: str = "success",
    db: Session = Depends(get_db),
):
    valid_status = status_filter if status_filter in {"Draft", "Open", "InProgress", "Resolved", "Rejected"} else None
    valid_priority = priority if priority in {"low", "medium", "high", "critical"} else None
    issues = crud.list_issues(db, status=valid_status, priority=valid_priority, q=q)
    return templates.TemplateResponse(
        request=request,
        name="issues_list.html",
        context={
            "issues": issues,
            "q": q or "",
            "status_filter": valid_status or "",
            "priority_filter": valid_priority or "",
            "message": msg,
            "message_type": msg_type,
        },
    )


@app.get("/issues/new", response_class=HTMLResponse)
def ui_new_issue_form(request: Request):
    return templates.TemplateResponse(request=request, name="issue_form.html", context={"issue": None})


@app.post("/issues/new", response_class=HTMLResponse)
def ui_create_issue(
    request: Request,
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("medium"),
    db: Session = Depends(get_db),
):
    form_data = {"title": title, "description": description, "priority": priority}
    try:
        payload = IssueCreate(title=title, description=description, priority=priority)
        issue = crud.create_issue(db, payload)
        return RedirectResponse(
            url=f"/issues/{issue.id}?msg={quote('Issue created successfully')}",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    except (ValidationError, ValueError):
        return templates.TemplateResponse(
            request=request,
            name="issue_form.html",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            context={"issue": None, "form_data": form_data, "error": "Please enter a valid title (3-120 chars) and priority."},
        )


@app.get("/issues/{issue_id}", response_class=HTMLResponse)
def ui_issue_detail(request: Request, issue_id: int, msg: str | None = None, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    return templates.TemplateResponse(
        request=request,
        name="issue_detail.html",
        context={"issue": issue, "message": msg, "message_type": "success"},
    )


@app.get("/issues/{issue_id}/edit", response_class=HTMLResponse)
def ui_edit_issue_form(request: Request, issue_id: int, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    return templates.TemplateResponse(request=request, name="issue_form.html", context={"issue": issue})


@app.post("/issues/{issue_id}/edit", response_class=HTMLResponse)
def ui_update_issue(
    request: Request,
    issue_id: int,
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("medium"),
    status_val: str = Form(..., alias="status"),
    db: Session = Depends(get_db),
):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    form_data = {"title": title, "description": description, "priority": priority, "status": status_val}
    try:
        payload = IssueUpdate(title=title, description=description, priority=priority, status=status_val)
        crud.update_issue(db, issue, payload)
        return RedirectResponse(
            url=f"/issues/{issue.id}?msg={quote('Issue updated successfully')}",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    except (ValidationError, ValueError):
        return templates.TemplateResponse(
            request=request,
            name="issue_form.html",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            context={"issue": issue, "form_data": form_data, "error": "Please check your inputs before saving."},
        )


@app.post("/issues/{issue_id}/delete")
def ui_delete_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    crud.delete_issue(db, issue)
    return RedirectResponse(
        url=f"/?msg={quote('Issue deleted')}&msg_type=warning",
        status_code=status.HTTP_303_SEE_OTHER,
    )


# --- JSON API Routes ---
@app.post("/issues", response_model=IssueResponse, status_code=status.HTTP_201_CREATED)
def create_issue_endpoint(payload: IssueCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_issue(db, payload)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to persist issue record.",
        ) from exc


@app.get("/issues", response_model=list[IssueResponse])
def list_issues_endpoint(
    status_filter: StatusType | None = Query(default=None, alias="status"),
    priority: PriorityType | None = None,
    q: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return crud.list_issues(db, status=status_filter, priority=priority, q=q, skip=skip, limit=limit)


@app.get("/issues/{issue_id}", response_model=IssueResponse)
def get_issue_endpoint(issue_id: int, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    return issue


@app.patch("/issues/{issue_id}", response_model=IssueResponse)
def update_issue_endpoint(issue_id: int, payload: IssueUpdate, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    try:
        return crud.update_issue(db, issue, payload)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update issue record.",
        ) from exc


@app.delete("/issues/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue_endpoint(issue_id: int, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found.")
    try:
        crud.delete_issue(db, issue)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete issue record.",
        ) from exc
