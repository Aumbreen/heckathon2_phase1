"""
TODO In-Memory Console App - Phase I Basic Level

A lightweight console-based task manager that stores all data exclusively
in runtime memory. Data is intentionally lost upon application exit.

Features:
- Add tasks with title and optional description
- List tasks with completion status indicators
- Update task title and description
- Mark tasks as complete or incomplete
- Delete tasks with confirmation

All data exists only in memory during runtime. No persistence.
"""

from typing import List, Dict, Optional


# In-memory storage for tasks
tasks: List[Dict[str, any]] = []
next_id: int = 1
MAX_TASKS: int = 1000


def display_menu() -> None:
    """Display the main menu with all available operations."""
    print("\n" + "=" * 55)
    print("TODO In-Memory Console App - Phase I Basic Level")
    print("=" * 55)
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Mark Complete")
    print("5. Mark Incomplete")
    print("6. Delete Task")
    print("7. Exit")
    print("=" * 55)


def get_user_choice() -> str:
    """Prompt user for menu selection and return input string."""
    return input("Please enter your choice (1-7): ").strip()


def get_task_by_id(task_id: int) -> Optional[Dict[str, any]]:
    """Find task by ID, return task if found, None otherwise."""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


def validate_task_id(input_str: str) -> Optional[int]:
    """Validate and convert task ID input, return int if valid, None otherwise."""
    try:
        task_id = int(input_str)
        if task_id > 0:
            return task_id
        return None
    except ValueError:
        return None


def validate_non_empty(input_str: str, field_name: str) -> bool:
    """Validate that input string is not empty, return True if valid."""
    if not input_str.strip():
        print(f"Error: {field_name} cannot be empty. Please try again.")
        return False
    return True


def display_error(message: str) -> None:
    """Display error message to user in polite, clear language."""
    print(f"\n❌ Error: {message}")


def display_success(message: str) -> None:
    """Display success message to user in polite, clear language."""
    print(f"\n✓ {message}")


def add_task() -> None:
    """Create a new task and add it to the in-memory task list."""
    global next_id

    if len(tasks) >= MAX_TASKS:
        display_error(f"Maximum task limit ({MAX_TASKS}) reached. Cannot add more tasks.")
        return

    print("\n--- Add New Task ---")

    # Get task title with validation
    while True:
        title = input("Enter task title: ").strip()
        if validate_non_empty(title, "Task title"):
            break

    # Get optional description
    description = input("Enter task description (optional, press Enter to skip): ").strip()

    # Create task dictionary
    new_task = {
        'id': next_id,
        'title': title,
        'description': description,
        'complete': False
    }

    # Add to task list
    tasks.append(new_task)
    display_success(f"Task added successfully. Task ID: {next_id}")

    # Increment ID for next task
    next_id += 1


def list_tasks() -> None:
    """Display all tasks with their ID, title, description, and status."""
    print("\n--- Task List ---")

    if not tasks:
        print("No tasks found. Create a task to get started!")
        return

    print(f"Total tasks: {len(tasks)}")
    print("-" * 55)

    for task in tasks:
        # Display status indicator
        status = "[X]" if task['complete'] else "[ ]"

        # Display task information
        print(f"{status} Task ID: {task['id']}")
        print(f"    Title: {task['title']}")

        # Display description if provided
        if task['description']:
            print(f"    Description: {task['description']}")

        print("-" * 55)


def update_task() -> None:
    """Update task title and/or description by ID."""
    print("\n--- Update Task ---")

    # Get task ID with validation
    while True:
        id_input = input("Enter task ID to update: ").strip()
        task_id = validate_task_id(id_input)

        if task_id is None:
            display_error("Invalid task ID. Please enter a positive number.")
            continue

        task = get_task_by_id(task_id)
        if not task:
            display_error(f"Task with ID {task_id} not found.")
            return

        break

    # Display current task information
    print(f"\nCurrent Task ID {task_id}:")
    print(f"  Title: {task['title']}")
    print(f"  Description: {task['description'] or '(no description)'}")

    # Get new title with validation
    print("\nEnter new information (leave blank to keep current value):")

    while True:
        new_title = input(f"New title (current: '{task['title']}'): ").strip()
        if not new_title:
            new_title = task['title']
            break
        if validate_non_empty(new_title, "Task title"):
            break

    # Get new description (optional)
    new_description = input(f"New description (current: '{task['description']}'): ").strip()
    if not new_description:
        new_description = task['description']

    # Update task
    task['title'] = new_title
    task['description'] = new_description

    display_success(f"Task {task_id} updated successfully.")


def mark_complete() -> None:
    """Mark task as complete by toggling status to True."""
    print("\n--- Mark Task Complete ---")

    # Get task ID with validation
    while True:
        id_input = input("Enter task ID to mark complete: ").strip()
        task_id = validate_task_id(id_input)

        if task_id is None:
            display_error("Invalid task ID. Please enter a positive number.")
            continue

        task = get_task_by_id(task_id)
        if not task:
            display_error(f"Task with ID {task_id} not found.")
            return

        break

    # Mark task as complete
    task['complete'] = True
    display_success(f"Task {task_id} marked as complete.")


def mark_incomplete() -> None:
    """Mark task as incomplete by toggling status to False."""
    print("\n--- Mark Task Incomplete ---")

    # Get task ID with validation
    while True:
        id_input = input("Enter task ID to mark incomplete: ").strip()
        task_id = validate_task_id(id_input)

        if task_id is None:
            display_error("Invalid task ID. Please enter a positive number.")
            continue

        task = get_task_by_id(task_id)
        if not task:
            display_error(f"Task with ID {task_id} not found.")
            return

        break

    # Mark task as incomplete
    task['complete'] = False
    display_success(f"Task {task_id} marked as incomplete.")


def delete_task() -> None:
    """Delete task by ID with user confirmation."""
    print("\n--- Delete Task ---")

    # Get task ID with validation
    while True:
        id_input = input("Enter task ID to delete: ").strip()
        task_id = validate_task_id(id_input)

        if task_id is None:
            display_error("Invalid task ID. Please enter a positive number.")
            continue

        task = get_task_by_id(task_id)
        if not task:
            display_error(f"Task with ID {task_id} not found.")
            return

        break

    # Display task to be deleted
    print(f"\nTask to delete:")
    print(f"  ID: {task['id']}")
    print(f"  Title: {task['title']}")
    print(f"  Description: {task['description'] or '(no description)'}")

    # Confirm deletion
    confirmation = input("\nAre you sure you want to delete this task? (yes/no): ").strip().lower()

    if confirmation in ['yes', 'y']:
        # Remove task from list
        tasks.remove(task)
        display_success(f"Task {task_id} deleted successfully.")
    else:
        print("\nDeletion cancelled. Task was not deleted.")


def handle_invalid_choice() -> None:
    """Handle invalid menu selections."""
    display_error("Invalid choice. Please enter a number between 1 and 7.")


def main() -> None:
    """Main application event loop."""
    print("\nWelcome to the TODO In-Memory Console App!")
    print("All tasks are stored in memory and will be lost when you exit.\n")

    # Main event loop
    while True:
        try:
            display_menu()
            choice = get_user_choice()

            if choice == '1':
                add_task()
            elif choice == '2':
                list_tasks()
            elif choice == '3':
                update_task()
            elif choice == '4':
                mark_complete()
            elif choice == '5':
                mark_incomplete()
            elif choice == '6':
                delete_task()
            elif choice == '7':
                # Exit the application
                print("\n" + "=" * 55)
                print("Thank you for using TODO In-Memory Console App.")
                print("All tasks will be lost upon exit.")
                print("=" * 55 + "\n")
                break
            else:
                handle_invalid_choice()

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\nExiting application...")
            print("All tasks will be lost upon exit.\n")
            break
        except Exception as e:
            # Handle unexpected errors gracefully
            display_error(f"An unexpected error occurred: {e}")
            print("Returning to main menu...\n")


if __name__ == "__main__":
    main()
