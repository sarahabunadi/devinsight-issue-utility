from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from backend import crud
from backend.database import Base, engine, get_db
from backend.schemas import IssueCreate, IssueResponse, IssueUpdate, PriorityType, StatusType

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevInsight Issue Utility API",
    version="0.3.0",
    description="Persistent issue-management backend built with FastAPI, SQLAlchemy, and SQLite.",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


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
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    return crud.list_issues(db, status=status_filter, priority=priority, skip=skip, limit=limit)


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
