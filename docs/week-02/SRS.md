# Week 02 — SRS (DevInsight AI Lite)

## 1. Users & Roles
- Reporter: Submits an issue report.
- Reviewer: Validates, prioritizes, and assigns the issue.
- Assignee / Developer: Updates status and resolves the issue.

## 2. Main Workflow
1. Reporter submits issue -> status becomes Open.
2. Reviewer checks fields -> assigns priority & owner.
3. Assignee fixes issue -> marks Resolved.
4. Unsuccessful path: Missing title/priority -> rejected with validation error; status stays Draft/Rejected.
## 3. Functional Requirements (FR)
- FR-01: The system shall allow a Reporter to submit a new issue with a title, description, and priority (Low/Medium/High).
- FR-02: The system shall reject any issue missing a title or valid priority and return a clear validation error message.
- FR-03: The system shall allow a Reviewer to assign an issue to a Developer and update its priority.
- FR-04: The system shall allow the Assignee to change an issue status (Open -> In Progress -> Resolved).
- FR-05: The system shall allow users to search and filter issues by ID, status, or priority.

## 4. Non-Functional Requirements (NFR)
- NFR-01 (Performance): Searching or filtering up to 1,000 issues shall return results in under 500 ms.
- NFR-02 (Validation/Reliability): 100% of invalid issue inputs must be caught before saving to storage.
- NFR-03 (Usability): Error messages must clearly state which field failed validation.
- NFR-04 (Security): Only authenticated/authorized roles may change issue status or assign owners.