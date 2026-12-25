from __future__ import annotations

from fastapi import HTTPException, status


def can_change(issue_owner_id: str | int | None, user_id: str | int, user_role: str) -> bool:
    if user_role == "admin":
        return True
    if issue_owner_id is None:
        return False
    return str(issue_owner_id) == str(user_id)


def require_can_change(issue_owner_id: str | int | None, user_id: str | int, user_role: str) -> None:
    if not can_change(issue_owner_id, user_id, user_role):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to modify this issue.",
        )
