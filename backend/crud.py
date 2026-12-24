from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from backend.models import Issue
from backend.schemas import IssueCreate, IssueUpdate


def create_issue(db: Session, payload: IssueCreate) -> Issue:
    issue = Issue(
        title=payload.title.strip(),
        description=payload.description.strip(),
        priority=payload.priority,
        status="Open",
    )
    try:
        db.add(issue)
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise


def list_issues(
    db: Session,
    status: str | None = None,
    priority: str | None = None,
    q: str | None = None,
    skip: int = 0,
    limit: int = 50,
) -> list[Issue]:
    query = db.query(Issue)
    if status:
        query = query.filter(Issue.status == status)
    if priority:
        query = query.filter(Issue.priority == priority)
    if q and q.strip():
        pattern = f"%{q.strip()}%"
        query = query.filter(or_(Issue.title.ilike(pattern), Issue.description.ilike(pattern)))
    return query.order_by(Issue.id.desc()).offset(skip).limit(limit).all()


def get_issue(db: Session, issue_id: int) -> Issue | None:
    return db.query(Issue).filter(Issue.id == issue_id).first()


def update_issue(db: Session, issue: Issue, payload: IssueUpdate) -> Issue:
    updates = payload.model_dump(exclude_unset=True)
    if "title" in updates and updates["title"] is not None:
        updates["title"] = updates["title"].strip()
    if "description" in updates and updates["description"] is not None:
        updates["description"] = updates["description"].strip()

    for field, value in updates.items():
        setattr(issue, field, value)

    try:
        db.commit()
        db.refresh(issue)
        return issue
    except SQLAlchemyError:
        db.rollback()
        raise


def delete_issue(db: Session, issue: Issue) -> None:
    try:
        db.delete(issue)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
