# Week 02 — User Stories & Acceptance Criteria

## US-01: Submit a New Issue (Maps to FR-01, FR-02, NFR-02, NFR-03)
- **As a** Reporter
- **I want to** submit an issue with a title, description, and priority (Low/Medium/High)
- **So that** the team can track and triage the problem.
- **Priority:** Must Have
- **Acceptance Criteria:**
  - **Given** a Reporter provides a valid title, description, and priority
  - **When** the issue is submitted
  - **Then** the issue is saved with status `Open` and a unique ID.
  - **Given** a Reporter omits the title or uses an invalid priority
  - **When** the issue is submitted
  - **Then** the system rejects it before saving and shows a clear field-level validation error.

## US-02: Triage and Assign an Issue (Maps to FR-03, NFR-04)
- **As a** Reviewer
- **I want to** validate an issue, set its priority, and assign it to a Developer
- **So that** the right person owns the fix.
- **Priority:** Must Have
- **Acceptance Criteria:**
  - **Given** an authorized Reviewer views an `Open` issue
  - **When** they assign an Assignee and update priority
  - **Then** the assignment and priority are persisted and visible on the issue.

## US-03: Update Issue Status to Resolved (Maps to FR-04, NFR-04)
- **As an** Assignee / Developer
- **I want to** transition an issue from `Open` to `In Progress` and then `Resolved`
- **So that** stakeholders know the current work state.
- **Priority:** Must Have
- **Acceptance Criteria:**
  - **Given** an authorized Assignee owns an issue
  - **When** they update the status along the valid workflow (`Open` -> `In Progress` -> `Resolved`)
  - **Then** the new status is saved with no invalid skip.

## US-04: Search and Filter Issues (Maps to FR-05, NFR-01)
- **As a** user (Reporter, Reviewer, or Assignee)
- **I want to** search and filter issues by ID, status, or priority
- **So that** I can quickly find relevant items.
- **Priority:** Should Have
- **Acceptance Criteria:**
  - **Given** a dataset of up to 1,000 issues
  - **When** I filter by ID, status, or priority
  - **Then** matching issues are returned in under 500 ms.