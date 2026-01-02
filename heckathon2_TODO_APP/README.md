# TODO In-Memory Console App - Phase I Basic Level

A lightweight console-based task manager that stores all data exclusively in runtime memory.

## Features

- **Add Tasks**: Create tasks with a required title and optional description
- **List Tasks**: View all tasks with completion status indicators ([ ] incomplete, [X] complete)
- **Update Tasks**: Modify task title and description
- **Mark Complete**: Mark tasks as complete
- **Mark Incomplete**: Mark tasks as incomplete
- **Delete Tasks**: Remove tasks with confirmation prompt

## Requirements

- Python 3.13 or higher
- No external dependencies (uses Python standard library only)

## Installation

No installation required. Simply clone or download the `todo_app.py` file.

## Usage

### Running the Application

```bash
python todo_app.py
```

or

```bash
python3 todo_app.py
```

### Main Menu

Upon launch, you will see a menu with the following options:

```
=======================================================
TODO In-Memory Console App - Phase I Basic Level
=======================================================
1. Add Task
2. List Tasks
3. Update Task
4. Mark Complete
5. Mark Incomplete
6. Delete Task
7. Exit
=======================================================

Please enter your choice (1-7):
```

### Example Workflow

#### 1. Add a Task

```
Please enter your choice (1-7): 1

--- Add New Task ---
Enter task title: Learn Python
Enter task description (optional, press Enter to skip): Complete Python basics course

✓ Task added successfully. Task ID: 1
```

#### 2. List All Tasks

```
Please enter your choice (1-7): 2

--- Task List ---
Total tasks: 1
-------------------------------------------------------
[ ] Task ID: 1
    Title: Learn Python
    Description: Complete Python basics course
-------------------------------------------------------
```

#### 3. Mark Task as Complete

```
Please enter your choice (1-7): 4

--- Mark Task Complete ---
Enter task ID to mark complete: 1

✓ Task 1 marked as complete.
```

#### 4. List Tasks to Verify Status

```
Please enter your choice (1-7): 2

--- Task List ---
Total tasks: 1
-------------------------------------------------------
[X] Task ID: 1
    Title: Learn Python
    Description: Complete Python basics course
-------------------------------------------------------
```

#### 5. Delete a Task

```
Please enter your choice (1-7): 6

--- Delete Task ---
Enter task ID to delete: 1

Task to delete:
  ID: 1
  Title: Learn Python
  Description: Complete Python basics course

Are you sure you want to delete this task? (yes/no): yes

✓ Task 1 deleted successfully.
```

#### 6. Exit the Application

```
Please enter your choice (1-7): 7

=======================================================
Thank you for using TODO In-Memory Console App.
All tasks will be lost upon exit.
=======================================================
```

## Important Notes

- **In-Memory Only**: All task data is stored in memory only and will be lost when you exit the application
- **Task IDs**: Task IDs are assigned sequentially starting from 1 and are never reused, even after deletion
- **Task Limit**: Maximum of 1000 tasks can be created in a single session
- **Unicode Support**: The application supports Unicode characters in task titles and descriptions (emoji, accents, non-Latin scripts)
- **Error Handling**: Invalid inputs (invalid IDs, empty titles, invalid menu selections) display clear error messages without crashing the application

## Error Handling Examples

### Invalid Task ID

```
--- Update Task ---
Enter task ID to update: abc

❌ Error: Invalid task ID. Please enter a positive number.
```

### Task Not Found

```
--- Mark Task Complete ---
Enter task ID to mark complete: 999

❌ Error: Task with ID 999 not found.
```

### Empty Task Title

```
--- Add New Task ---
Enter task title:

Error: Task title cannot be empty. Please try again.
Enter task title: My Task
```

### Maximum Task Limit

```
--- Add New Task ---

❌ Error: Maximum task limit (1000) reached. Cannot add more tasks.
```

## Keyboard Shortcuts

- **Ctrl+C**: Exit the application immediately (with data loss warning)

## Specifications

- **Language**: Python 3.13+
- **Dependencies**: Python standard library only
- **Platform**: Any platform supporting Python 3.13+
- **Data Persistence**: None (intentional in-memory only design)

## Governing Documents

- **Specification**: [specs/001-basic-todo-console/spec.md](specs/001-basic-todo-console/spec.md)
- **Implementation Plan**: [specs/001-basic-todo-console/plan.md](specs/001-basic-todo-console/plan.md)
- **Constitution**: [sp.constitution](sp.constitution)

## License

This project is developed as part of the TODO In-Memory Console App implementation following Spec-Kit Plus methodology.
