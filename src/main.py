"""Main entry point for the Polished CLI Todo application.

This module orchestrates the interactive command loop, integrating UI components
with business logic operations.
"""

from typing import Optional

from operations import (
    add_task,
    delete_task,
    mark_complete,
    update_task,
    view_tasks,
)
from storage import find_task_by_id
from ui import (
    confirm_action,
    console,
    display_task_table,
    error,
    info,
    menu,
    prompt_for_description,
    prompt_for_task_id,
    prompt_for_title,
    success,
    welcome_banner,
)


def workflow_add_task() -> None:
    """Execute add task workflow (US2).

    Steps:
        1. Prompt for title
        2. Prompt for description (optional)
        3. Create task via add_task()
        4. Display success or error message

    Example:
        Task title: Buy groceries
        Description (optional): Milk and eggs
        ✓ Task added successfully! (ID: 1)
    """
    console.print("\n[bold]➕ Add New Task[/bold]")

    title = prompt_for_title()

    # Validate title (operations.py will also validate)
    if not title.strip():
        error("Task title cannot be empty.")
        return

    description = prompt_for_description()

    # Call business logic
    task = add_task(title, description)

    if task:
        success(f"Task added successfully! (ID: {task.id})")
    else:
        error("Failed to add task. Please try again.")


def workflow_view_tasks() -> None:
    """Execute view tasks workflow (US1).

    Steps:
        1. Retrieve all tasks via view_tasks()
        2. Display in Rich table via display_task_table()
        3. Handle empty state

    Example:
        ┏━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━┓
        ┃ ID ┃ Title     ┃ Description ┃ Status ┃ Created         ┃
        ┡━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━┩
        │  1 │ Buy milk  │ 2% milk     │ ○      │ 2025-01-01 ...  │
        └────┴───────────┴─────────────┴────────┴─────────────────┘
    """
    console.print("\n[bold]📋 View All Tasks[/bold]")

    tasks = view_tasks()

    if not tasks:
        info("No tasks yet. Add your first task!")
    else:
        display_task_table(tasks)


def workflow_mark_complete() -> None:
    """Execute mark complete workflow (US3).

    Steps:
        1. Display current tasks
        2. Prompt for task ID
        3. Toggle completion via mark_complete()
        4. Display success or error message

    Example:
        Task ID: 1
        ✓ Task marked as completed!
    """
    console.print("\n[bold]✅ Mark Task Complete[/bold]")

    # Show tasks first
    tasks = view_tasks()
    if not tasks:
        info("No tasks to mark complete.")
        return

    display_task_table(tasks)

    task_id = prompt_for_task_id()

    # Get task to show current status
    task = find_task_by_id(task_id)
    if task is None:
        error(f"Task ID {task_id} not found.")
        return

    # Toggle status
    result = mark_complete(task_id)

    if result:
        new_status = "completed" if task.completed else "pending"
        success(f"Task marked as {new_status}!")
    else:
        error("Failed to update task status.")


def workflow_update_task() -> None:
    """Execute update task workflow (US4).

    Steps:
        1. Display current tasks
        2. Prompt for task ID
        3. Prompt for new title (optional, press Enter to keep)
        4. Prompt for new description (optional, press Enter to keep)
        5. Update task via update_task()
        6. Display success or error message

    Example:
        Task ID: 1
        Task title [Buy milk]: Buy groceries
        Description (optional) [2% milk]: Milk, eggs, bread
        ✓ Task updated successfully!
    """
    console.print("\n[bold]✏️  Update Task[/bold]")

    # Show tasks first
    tasks = view_tasks()
    if not tasks:
        info("No tasks to update.")
        return

    display_task_table(tasks)

    task_id = prompt_for_task_id()

    # Find task to get current values
    task = find_task_by_id(task_id)
    if task is None:
        error(f"Task ID {task_id} not found.")
        return

    # Show current values and prompt for updates
    info(f"Current title: {task.title}")
    info(f"Current description: {task.description}")
    console.print("\n[dim]Press Enter to keep current value[/dim]")

    new_title_input = prompt_for_title(default=task.title)
    new_desc_input = prompt_for_description(default=task.description)

    # Determine what changed
    new_title: Optional[str] = (
        new_title_input if new_title_input != task.title else None
    )
    new_desc: Optional[str] = (
        new_desc_input if new_desc_input != task.description else None
    )

    # If nothing changed, inform user
    if new_title is None and new_desc is None:
        info("No changes made.")
        return

    # Call business logic
    result = update_task(task_id, new_title, new_desc)

    if result:
        success("Task updated successfully!")
    else:
        error("Failed to update task. Title cannot be empty.")


def workflow_delete_task() -> None:
    """Execute delete task workflow (US5).

    Steps:
        1. Display current tasks
        2. Prompt for task ID
        3. Confirm deletion
        4. Delete task via delete_task()
        5. Display success or error message

    Example:
        Task ID: 1
        Delete this task? (y/n): y
        ✓ Task deleted successfully!
    """
    console.print("\n[bold]🗑️  Delete Task[/bold]")

    # Show tasks first
    tasks = view_tasks()
    if not tasks:
        info("No tasks to delete.")
        return

    display_task_table(tasks)

    task_id = prompt_for_task_id()

    # Verify task exists
    task = find_task_by_id(task_id)
    if task is None:
        error(f"Task ID {task_id} not found.")
        return

    # Confirm deletion
    confirmed = confirm_action("Delete this task?")

    if not confirmed:
        info("Deletion cancelled.")
        return

    # Call business logic
    result = delete_task(task_id)

    if result:
        success("Task deleted successfully!")
    else:
        error("Failed to delete task.")


def main_menu_loop() -> None:
    """Run the main interactive menu loop.

    Loop behavior:
        1. Display welcome banner (first time only)
        2. Display menu options
        3. Prompt for choice (1-6)
        4. Execute corresponding workflow
        5. Repeat until user exits (choice 6)

    Menu options:
        [1] View all tasks
        [2] Add new task
        [3] Mark task complete
        [4] Update task
        [5] Delete task
        [6] Exit

    Example session:
        ✨ Polished CLI Todo - Phase I ✨

        Main Menu:
          [1] View all tasks
          [2] Add new task
          ...
          [6] Exit

        Choice: 2
        ➕ Add New Task
        ...
    """
    # Show welcome banner once at startup
    welcome_banner()

    while True:
        # Display menu
        menu()

        # Get user choice
        try:
            choice = console.input("\n[bold]Choice:[/bold] ").strip()
        except (KeyboardInterrupt, EOFError):
            # Handle Ctrl+C or Ctrl+D gracefully
            console.print("\n")
            info("Goodbye! 👋")
            break

        # Route to workflows
        if choice == "1":
            workflow_view_tasks()
        elif choice == "2":
            workflow_add_task()
        elif choice == "3":
            workflow_mark_complete()
        elif choice == "4":
            workflow_update_task()
        elif choice == "5":
            workflow_delete_task()
        elif choice == "6":
            info("Goodbye! 👋")
            break
        else:
            error("Invalid choice. Please select 1-6.")


def main() -> None:
    """Application entry point.

    Starts the main menu loop with error handling for unexpected exceptions.
    """
    try:
        main_menu_loop()
    except Exception as e:
        error(f"Unexpected error: {e}")
        console.print_exception()


if __name__ == "__main__":
    main()
