from source.models import Issue, VALID_PRIORITIES, VALID_STATUSES


def validate_issues(raw_issues):
    valid_issues = []
    errors = []
    seen_ids = set()

    for index, item in enumerate(raw_issues, start=1):
        issue_id = str(item.get("issue_id", "")).strip()
        title = str(item.get("title", "")).strip()
        priority = str(item.get("priority", "")).strip().lower()
        status = str(item.get("status", "")).strip().lower()

        if not issue_id:
            errors.append(f"Row {index}: Missing issue_id")
            continue

        if issue_id in seen_ids:
            errors.append(f"Row {index}: Duplicate issue_id '{issue_id}'")
            continue

        if not title:
            errors.append(f"Row {index} ({issue_id}): Missing title")
            continue

        if priority not in VALID_PRIORITIES:
            errors.append(f"Row {index} ({issue_id}): Invalid priority '{priority}'")
            continue

        if status not in VALID_STATUSES:
            errors.append(f"Row {index} ({issue_id}): Invalid status '{status}'")
            continue

        seen_ids.add(issue_id)
        valid_issues.append(Issue(issue_id, title, priority, status))

    return valid_issues, errors 
def build_id_index(issues):
    id_map = {}
    for issue in issues:
        id_map[issue.issue_id] = issue
    return id_map


def search_issues(issues, query="", priority=None, status=None):
    query_clean = query.strip().lower()
    results = []

    for issue in issues:
        matches_query = (
            not query_clean
            or query_clean in issue.issue_id.lower()
            or query_clean in issue.title.lower()
        )
        matches_priority = not priority or issue.priority == priority.strip().lower()
        matches_status = not status or issue.status == status.strip().lower()

        if matches_query and matches_priority and matches_status:
            results.append(issue)

    return results 
PRIORITY_RANK = {
    "critical": 1,
    "high": 2,
    "medium": 3,
    "low": 4,
}


def sort_issues(issues, by="priority", descending=False):
    if by == "priority":
        return sorted(
            issues,
            key=lambda issue: PRIORITY_RANK.get(issue.priority, 99),
            reverse=descending,
        )
    if by == "status":
        return sorted(
            issues, key=lambda issue: issue.status, reverse=descending
        )
    if by == "id":
        return sorted(
            issues, key=lambda issue: issue.issue_id, reverse=descending
        )
    return sorted(
        issues, key=lambda issue: issue.title.lower(), reverse=descending
    )


def build_summary(issues, errors):
    by_priority = {}
    by_status = {}

    for issue in issues:
        by_priority[issue.priority] = by_priority.get(issue.priority, 0) + 1
        by_status[issue.status] = by_status.get(issue.status, 0) + 1

    return {
        "total_valid": len(issues),
        "total_errors": len(errors),
        "by_priority": by_priority,
        "by_status": by_status,
    }