VALID_PRIORITIES = {"low", "medium", "high", "critical"}
VALID_STATUSES = {"open", "in_progress", "resolved", "closed"}


class Issue:
    def __init__(self, issue_id, title, priority, status):
        if priority not in VALID_PRIORITIES:
            raise ValueError(f"Invalid priority: {priority}")
        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status: {status}")

        self.issue_id = issue_id
        self.title = title
        self.priority = priority
        self.status = status