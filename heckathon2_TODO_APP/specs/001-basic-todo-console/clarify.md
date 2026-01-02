# Clarifications: TODO In-Memory Console App - Phase I Basic Level

**Feature Branch**: `001-basic-todo-console`
**Created**: 2026-01-01
**Status**: Draft

## Session 2026-01-01

### Clarification 1: Maximum Task Limit

**Question**: Should the application enforce a maximum limit on the number of tasks that can be created in a single session?

**Answer**: Enforce 1000 task limit - Practical, prevents issues, exceeds normal usage patterns

**Rationale**: A 1000 task limit is reasonable for a console-based single-user application. It prevents memory exhaustion and maintains predictable performance. Most users will create far fewer than 100 tasks in a session, so this limit will not impact typical usage.

**Impact**:
- Adds FR-003: System MUST enforce a maximum of 1000 tasks in a single session
- Requires error handling when limit is reached
- Provides clear bounds for memory management

### Clarification 2: Delete Confirmation

**Question**: Should the application require user confirmation before deleting a task?

**Answer**: Require confirmation (Yes/No prompt) - Prevents accidental task deletion

**Rationale**: A simple confirmation prompt ("Are you sure you want to delete this task? (y/n)") prevents accidental data loss. Since tasks are already temporary (lost on exit), preventing accidental deletion during the session improves user experience with minimal added friction.

**Impact**:
- Adds confirmation step to delete task workflow
- Requires additional user interaction but improves safety
- Aligns with graceful error handling requirement

### Clarification 3: Task ID Reuse

**Question**: When a task is deleted, should its ID be reused for the next created task?

**Answer**: Never reuse IDs - Continue sequential (1, 2, 3... even after deletion)

**Rationale**: Task IDs are always unique and never change, which is simpler for users to track. Reusing IDs could cause confusion if a user references "task 2" not realizing it's been replaced. This maintains consistency throughout the session.

**Impact**:
- Simpler implementation - just increment next_id counter
- Clear, predictable ID behavior
- Prevents confusion about task identity

## Remaining Ambiguities

None identified at this time. Specification is clear and ready for implementation planning.

## Recommended Next Steps

1. Run `/sp.plan` to generate implementation plan
2. Run `/sp.tasks` to create task list for implementation
3. Begin implementation following constitution and specification requirements
