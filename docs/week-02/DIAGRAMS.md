# Week 02 - Diagrams (DevInsight AI Lite)

## 1. Issue State Diagram
```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Rejected : Validation Failed (FR-02)
    Rejected --> Draft : Fix Fields
    Draft --> Open : Submit Valid Issue (FR-01)
    Open --> InProgress : Assign & Start Work (FR-03, FR-04)
    InProgress --> Resolved : Complete Fix (FR-04)
    Resolved --> [*]
```

## 2. Issue Submission & Triage Sequence Diagram
```mermaid
sequenceDiagram
    actor Reporter
    actor Reviewer
    actor Assignee
    participant System
    Reporter->>System: Submit issue (title, description, priority)
    System->>System: Validate inputs (FR-02, NFR-02)
    alt Invalid input
        System-->>Reporter: Validation error by field (NFR-03)
    else Valid input
        System-->>Reporter: Issue created (status: Open)
        Reviewer->>System: Review, set priority & assign owner (FR-03, NFR-04)
        System-->>Assignee: Issue assigned
        Assignee->>System: Update status (In Progress -> Resolved) (FR-04)
        System-->>Reviewer: Status updated
    end
```

## 3. Search & Filter Activity Diagram
```mermaid
flowchart TD
    A([Start]) --> B["Enter filter: ID, status, or priority"]
    B --> C["Query issue store up to 1,000 items"]
    C --> D{"Matches found?"}
    D -- Yes --> E["Return results under 500 ms"]
    D -- No --> F["Return empty list message"]
    E --> G([End])
    F --> G
```
