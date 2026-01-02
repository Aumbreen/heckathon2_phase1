# ADR-001: In-Memory Data Structure Architecture

- **Status:** Accepted
- **Date:** 2026-01-01
- **Feature:** 001-basic-todo-console
- **Context:** The application requirements specify a Phase I Basic Level todo manager that operates exclusively in memory using the Python standard library. We need a structure that balances simplicity for Basic Level implementation while allowing for future extensions.

## Decision

We chose to implement the task storage using a **List of Dictionaries** (`List[Dict[str, any]]`) where each dictionary represents a `Task` entity with the following fields:
- `id`: Unique sequential integer
- `title`: String
- `description`: String (optional)
- `complete`: Boolean

## Consequences

### Positive
- High accessibility: Native Python structures require no external libraries and follow the project's simplicity mandate.
- Performance: Dictionary lookups and list operations are extremely fast for the 1000-task limit.
- Serialization-ready: Dictionaries easily map to JSON if future phases require persistence.

### Negative
- Lacks type safety: Dictionaries are less rigid than custom Classes or Dataclasses (though mitigated by Type Hints).

## Alternatives Considered
- **Custom Classes**: Rejected for Phase I to favor "Function-First Architecture" defined in the Constitution, avoiding unnecessary boilerplate.
- **SQLite/Files**: Rejected as the Specification explicitly forbids any form of persistence.

## References
- Feature Spec: specs/001-basic-todo-console/spec.md
- Implementation Plan: specs/001-basic-todo-console/plan.md
