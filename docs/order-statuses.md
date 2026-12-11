# Order statuses

## Statuses

Pending, Confirmed, Processing, Dispatched, Completed, Cancelled

## Allowed changes

```mermaid
stateDiagram-v2
  [*] --> Pending
  Pending --> Confirmed
  Pending --> Cancelled
  Confirmed --> Processing
  Confirmed --> Cancelled
  Processing --> Dispatched
  Processing --> Cancelled
  Dispatched --> Completed
  Completed --> [*]
  Cancelled --> [*]
```

## Rules

- A new order always starts as Pending (CR-21).
- Only an administrator can change an order's status (FR-28).
- Only the changes shown above are allowed; anything else is rejected.
- Completed and Cancelled are final.
- When an order is cancelled, the quantity of each item is returned to the stock of its variant.
- Customers cannot change statuses in version 1.