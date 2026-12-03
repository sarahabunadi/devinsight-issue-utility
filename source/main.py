from source.processor import (
    build_id_index,
    build_summary,
    search_issues,
    sort_issues,
    validate_issues,
)

SAMPLE_ISSUES = [
    {"issue_id": "ISS-1", "title": "Login button fails", "priority": "high", "status": "open"},
    {"issue_id": "ISS-2", "title": "Add export to CSV", "priority": "low", "status": "in_progress"},
    {"issue_id": "ISS-3", "title": "Crash on empty filter", "priority": "critical", "status": "open"},
    {"issue_id": "ISS-4", "title": "Fix typo in header", "priority": "medium", "status": "closed"},
    {"issue_id": "ISS-5", "title": "Slow search query", "priority": "high", "status": "resolved"},
]

BOUNDARY_AND_INVALID_ISSUES = [
    {"issue_id": "ISS-1", "title": "Duplicate ID test", "priority": "low", "status": "open"},
    {"issue_id": "ISS-6", "title": "   ", "priority": "medium", "status": "open"},
    {"issue_id": "ISS-7", "title": "Bad priority", "priority": "urgent", "status": "open"},
]


def run_demo():
    try:
        all_records = SAMPLE_ISSUES + BOUNDARY_AND_INVALID_ISSUES
        valid_issues, errors = validate_issues(all_records)

        print("=== VALID ISSUES (SORTED BY PRIORITY) ===")
        for item in sort_issues(valid_issues, by="priority"):
            print(f"- [{item.priority.upper()}] {item.issue_id}: {item.title} ({item.status})")

        print("\n=== SEARCH ('login') ===")
        for item in search_issues(valid_issues, query="login"):
            print(f"- {item.issue_id}: {item.title}")

        id_index = build_id_index(valid_issues)
        print("\n=== DIRECT LOOKUP BY ID ('ISS-3') ===")
        if "ISS-3" in id_index:
            print(f"- Found: {id_index['ISS-3'].title}")

        print("\n=== SUMMARY ===")
        print(build_summary(valid_issues, errors))

        print("\n=== ERRORS ===")
        for err in errors:
            print(f"- {err}")

        # اختبار حالة قائمة فارغة
        empty_valid, empty_errors = validate_issues([])
        print("\n=== EMPTY LIST TEST ===")
        print("Valid:", len(empty_valid), "Errors:", len(empty_errors))

    except Exception as exc:
        print(f"Unexpected error: {exc}")


if __name__ == "__main__":
    run_demo()