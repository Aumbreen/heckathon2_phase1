# Implementation Plan: TODO In-Memory Console App - Phase I Basic Level

**Branch**: `001-basic-todo-console` | **Date**: 2026-01-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-basic-todo-console/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a lightweight console-based TODO management application that operates exclusively in runtime memory with no persistence. The application provides five core features: creating tasks with title and description, listing tasks with status indicators, updating task details, deleting tasks by ID, and marking tasks as complete or incomplete. The implementation follows the constitution's requirements for Python 3.13+ with standard library only, function-first architecture, menu-driven interface with Unicode support, and graceful error handling. The solution uses a simple in-memory data structure (list of dictionaries) to store tasks, with a main event loop handling user interactions through a text-based menu. All features are delivered in a single `todo_app.py` file with clear separation of concerns using pure functions.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory only (no file system, database, or persistence of any kind)
**Testing**: Manual testing through interactive console sessions
**Target Platform**: Console-based application on any platform supporting Python 3.13+
**Project Type**: Single project - single file application
**Performance Goals**: Menu display within 1 second, task creation within 10 seconds, task listing within 1 second
**Constraints**: Must fit in single file `todo_app.py`, maintain only 3 root files total (todo_app.py, README.md, sp.constitution), in-memory data only, no network features, no external dependencies
**Scale/Scope**: Single user, single session application with data lost on exit

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ **Python Standard Library Only**: Using only Python 3.13+ standard library, no external packages - PASSED
- ✅ **In-Memory Only Philosophy**: All data in runtime memory, no persistence - PASSED
- ✅ **Code Quality Standards**: Will follow PEP 8 and PEP 257, use type hints, descriptive naming, function-first approach - PASSED
- ✅ **User Experience Requirements**: Menu-driven interface, polite international English, Unicode support, graceful error handling - PASSED
- ✅ **Safety and Ethics**: No persistence, no logging, no network communication, no telemetry - PASSED
- ✅ **Project Structure**: Exactly three root files (todo_app.py, README.md, sp.constitution) - PASSED
- ✅ **Function-First Architecture**: Functions preferred over classes, composable functions for data manipulation - PASSED

**GATE STATUS**: ✅ **PASSED** - All constitution requirements satisfied. No violations detected.

## Project Structure

### Documentation (this feature)

```text
specs/001-basic-todo-console/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
todo_app.py             # Complete runnable application (single file)
README.md               # Usage instructions and feature description
sp.constitution          # Project governing document (unchanged)
```

**Structure Decision**: Single-file structure mandated by constitution. All application logic contained in `todo_app.py` at repository root. No subdirectories or additional files permitted. Documentation and governance files follow project structure requirements.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. Complexity tracking table not required.

---

# Phase 0: Research

## Research Questions

1. **Data structure for in-memory task storage**: What is the most appropriate Python data structure for storing tasks in memory while supporting efficient add, update, delete, and list operations?

2. **Menu-driven console interface patterns**: What are the established patterns for implementing robust menu-driven console applications in Python?

3. **Unicode handling in console applications**: What are the best practices for handling Unicode input/output in Python console applications, especially for international users?

4. **Input validation and error handling**: What are the recommended approaches for validating user input and handling errors gracefully in console applications?

## Research Findings

### Task Storage Data Structure

**Decision**: Use a list of dictionaries to store tasks in memory.

**Rationale**: A list of dictionaries provides simplicity and clarity while supporting all required operations:
- Adding tasks: `tasks.append()` is O(1)
- Listing tasks: Linear iteration is acceptable for single-user console app
- Updating tasks: List comprehension or direct indexing with ID lookup
- Deleting tasks: List comprehension to filter out deleted task
- Clear, readable structure that aligns with function-first approach

**Alternatives Considered**:
- Dictionary with task IDs as keys: Faster lookups by ID but requires manual ID management and reordering
- Custom Task class: Violates function-first preference, adds unnecessary complexity
- List of namedtuples: Efficient but immutable fields would require complete recreation for updates

### Menu-Driven Console Interface Patterns

**Decision**: Implement a main event loop with while True, using input() for user selection and conditional dispatching.

**Rationale**: This pattern is simple, well-understood, and aligns with Python console application best practices:
- Clear control flow that's easy to read and maintain
- Straightforward to add/remove menu options
- Supports immediate feedback and error handling naturally
- Consistent with function-first architecture (each menu option calls a function)

**Alternatives Considered**:
- External CLI libraries (like Click or argparse): Violates standard library only constraint
- State machine pattern: Over-complex for simple menu-driven app
- Recursive menu calls: Can cause stack issues for prolonged use

### Unicode Handling in Console Applications

**Decision**: Use UTF-8 encoding for all input/output operations and rely on Python 3's default string handling.

**Rationale**: Python 3 strings are Unicode by default, and most modern terminals support UTF-8:
- No special encoding handling needed for basic Unicode support
- input() and print() handle Unicode natively in Python 3.13+
- Emoji, accented characters, and non-Latin scripts work without additional effort
- Simplest approach that meets constitution requirements

**Alternatives Considered**:
- Explicit encoding/decoding: Unnecessary complexity with Python 3's Unicode strings
- Third-party libraries: Violates standard library only constraint
- Terminal detection: Adds complexity with limited benefit for this use case

### Input Validation and Error Handling

**Decision**: Use try-except blocks with ValueError for numeric input, simple validation functions for non-empty strings, and immediate user feedback for all errors.

**Rationale**: This approach provides robust error handling while maintaining simplicity:
- Validates input before attempting operations
- Provides clear, polite error messages to user
- Returns to main menu after errors (never crashes)
- Covers all edge cases specified in user stories

**Alternatives Considered**:
- Input validation libraries: Violates standard library only constraint
- Regex for complex validation: Overkill for this use case
- Silent failures: Violates immediate feedback requirement

---

# Phase 1: Design & Contracts

## Data Model

### Task Entity

```python
Task: {
    id: int              # Unique sequential identifier starting from 1
    title: str            # Required, can include Unicode characters
    description: str      # Optional, can include Unicode and multiple lines
    complete: bool        # False by default, True when marked complete
}
```

**Storage**: List of dictionaries in memory
**Lifecycle**: Exists only during runtime, destroyed on application exit
**Invariants**:
- IDs are unique and sequential (1, 2, 3, ...)
- Title is never empty after validation
- Description may be empty string if user provides none
- Complete flag is boolean (True or False)

**State Transitions**:
- Created (complete=False) → Marked Complete (complete=True)
- Complete (complete=True) → Marked Incomplete (complete=False)
- Any state → Deleted (removed from list)
- Any state → Updated (title and/or description modified)

### Application State

```python
ApplicationState: {
    tasks: List[Task]    # List of task dictionaries
    next_id: int          # Next ID to assign (starts at 1)
}
```

**Initialization**: tasks = empty list, next_id = 1 on application launch

## Contracts

### Internal API Contracts (Function Signatures)

Since this is a console application with external API, contracts are defined as internal function interfaces.

```python
def display_menu() -> None
    """Display the main menu with all available options."""

def get_user_choice() -> str
    """Prompt user for menu selection and return input string."""

def add_task(tasks: List[Task], next_id: int) -> Tuple[List[Task], int]
    """Create a new task and return updated tasks list and next_id."""

def list_tasks(tasks: List[Task]) -> None
    """Display all tasks with their ID, title, description, and status."""

def update_task(tasks: List[Task]) -> List[Task]
    """Update task by ID and return updated tasks list."""

def mark_complete(tasks: List[Task]) -> List[Task]
    """Mark task as complete and return updated tasks list."""

def mark_incomplete(tasks: List[Task]) -> List[Task]
    """Mark task as incomplete and return updated tasks list."""

def delete_task(tasks: List[Task]) -> List[Task]
    """Delete task by ID and return updated tasks list."""

def validate_task_id(input_str: str, tasks: List[Task]) -> Optional[int]
    """Validate and convert task ID input, return int if valid, None otherwise."""

def validate_non_empty(input_str: str, field_name: str) -> bool
    """Validate that input string is not empty, return True if valid."""

def get_task_by_id(tasks: List[Task], task_id: int) -> Optional[Task]
    """Find task by ID, return task if found, None otherwise."""

def display_error(message: str) -> None
    """Display error message to user in polite, clear language."""

def display_success(message: str) -> None
    """Display success message to user in polite, clear language."""

def main() -> None
    """Main application event loop."""
```

**Error Handling**: All functions handle errors gracefully with try-except blocks and return to main menu without crashing.

## Quickstart

### Running the Application

1. **Prerequisites**:
   - Python 3.13 or higher installed
   - No external dependencies required (standard library only)

2. **Launch**:
   ```bash
   python todo_app.py
   ```
   or
   ```bash
   python3 todo_app.py
   ```

3. **Main Menu**: Upon launch, you will see a menu with the following options:
   ```
   TODO In-Memory Console App - Phase I Basic Level
   ============================================
   1. Add Task
   2. List Tasks
   3. Update Task
   4. Mark Complete
   5. Mark Incomplete
   6. Delete Task
   7. Exit

   Please enter your choice (1-7):
   ```

4. **Basic Workflow Example**:

   **Add a task**:
   - Select option 1
   - Enter task title: "Learn Python"
   - Enter description (optional): "Complete Python basics course"
   - System confirms: "Task added successfully. Task ID: 1"

   **List tasks**:
   - Select option 2
   - System displays all tasks with their status

   **Mark task as complete**:
   - Select option 4
   - Enter task ID: 1
   - System confirms: "Task 1 marked as complete."

   **Exit application**:
   - Select option 7
   - System displays: "Thank you for using TODO In-Memory Console App. All tasks will be lost."
   - Application terminates, losing all in-memory data

5. **Important Notes**:
   - All task data is stored in memory only and will be lost when you exit
   - Task IDs are assigned sequentially starting from 1
   - Invalid inputs will display clear error messages and return to the main menu
   - The application supports Unicode characters (emoji, accents, non-Latin scripts)
   - No data is saved to files or sent to any external service

---

# Phase 1: Agent Context Update

**Status**: Not applicable - This is a single-file console application with no external agent context to update beyond the constitution and specification documents already provided.

---

# Constitution Check Re-evaluation

After Phase 1 design:

- ✅ **All original gates remain PASSED**
- ✅ **No new violations introduced**
- ✅ **Design aligns with constitution principles**

**FINAL GATE STATUS**: ✅ **PASSED** - Ready to proceed to Phase 2 (Task Generation via `/sp.tasks`)

---
