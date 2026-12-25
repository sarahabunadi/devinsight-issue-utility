from __future__ import annotations

from fastapi import Depends, FastAPI
from pydantic import BaseModel

from app.config import get_settings
from app.deps import CurrentUser, require_admin, require_login
from app.error_handlers import register_error_handlers
from app.ml.predictor import CategoryPredictor
from app.security import hash_password
from app.services.issues import require_can_change

app = FastAPI(title="DevInsight Issue Utility")
register_error_handlers(app)

_predictor: CategoryPredictor | None = None


def get_predictor() -> CategoryPredictor | None:
    global _predictor
    if _predictor is None:
        settings = get_settings()
        _predictor = CategoryPredictor.load(settings.model_path)
    return _predictor


class RegisterRequest(BaseModel):
    email: str
    password: str
    role: str | None = None


class IssueUpdateRequest(BaseModel):
    owner_id: str
    title: str


@app.get("/health")
def health() -> dict[str, object]:
    predictor = get_predictor()
    return {"status": "ok", "model_loaded": predictor is not None}


@app.post("/auth/register", status_code=201)
def register(payload: RegisterRequest) -> dict[str, str]:
    _ = hash_password(payload.password)
    # Always force member role; ignore any client-supplied admin role.
    return {"email": payload.email, "role": "member"}


@app.get("/me")
def me(user: CurrentUser = Depends(require_login)) -> dict[str, str]:
    return {"subject": user.subject, "role": user.role}


@app.get("/admin/summary")
def admin_summary(user: CurrentUser = Depends(require_admin)) -> dict[str, str]:
    return {"admin": user.subject, "status": "ok"}


@app.post("/issues/{issue_id}/update")
def update_issue(
    issue_id: str,
    payload: IssueUpdateRequest,
    user: CurrentUser = Depends(require_login),
) -> dict[str, str]:
    require_can_change(payload.owner_id, user.subject, user.role)
    return {"id": issue_id, "title": payload.title}
