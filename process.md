# Process diagrams (assumed process for a fictional company)

## Current
```mermaid
flowchart LR
  A[Raise PO] --> B[Manual approval] --> C[Vendor sends invoice] --> D[Manual invoice entry] --> E[Payment]
```

## Proposed
```mermaid
flowchart LR
  A[Raise PO] --> B{Approved in 3 days?}
  B -- No --> X[Escalate to backup approver] --> C
  B -- Yes --> C[Vendor sends invoice] --> D{Duplicate?}
  D -- Yes --> H[Hold and review]
  D -- No --> M{Matches PO?}
  M -- No --> H
  M -- Yes --> P[Schedule payment before due date]
```
