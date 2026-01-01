"""Business logic operations for the Polished CLI Todo application.

This module implements all CRUD operations for task management:
- Add Task (create)
- View Tasks (read)
- Update Task (update)
- Delete Task (delete)
- Mark Complete (status toggle)
"""

from typing import Optional

from models import Task
from storage import (
    add_task_to_storage,
    find_task_by_id,
    get_all_tasks,
    get_next_id,
    remove_task,
)


def view_tasks() -> list[Task]:
    """Retrieve all tasks from storage.

    Returns:
        List of all tasks in creation order

    Example:
        >>> tasks = view_tasks()
        >>> len(tasks)
        0
        >>> add_task("Task 1", "Description 1")
        >>> tasks = view_tasks()
        >>> len(tasks)
        1
    """
    return get_all_tasks()


def add_task(title: str, description: str) -> Optional[Task]:
    """Create a new task with title and description.

    Args:
        title: Task title (required, non-empty after strip)
        description: Task description (optional, can be empty)

    Returns:
        Created Task object if successful, None if validation fails

    Validation:
        - Title must be non-empty after stripping whitespace
        - Description can be empty
        - ID auto-generated sequentially
        - Completed defaults to False
        - Created_at auto-generated

    Example:
        >>> task = add_task("Buy groceries", "Milk and eggs")
        >>> task is not None
        True
        >>> task.title
        'Buy groceries'
        >>> task.completed
        False
        >>> # Empty title fails
        >>> task = add_task("", "Description")
        >>> task is None
        True
    """
    # Validate title
    if not title.strip():
        return None

    # Create task with auto-generated ID
    task = Task(
        id=get_next_id(),
        title=title.strip(),
        description=description.strip(),
        completed=False,
    )

    # Add to storage
    add_task_to_storage(task)
    return task


def mark_complete(task_id: int) -> bool:
    """Toggle task completion status.

    Args:
        task_id: ID of task to toggle

    Returns:
        True if status toggled, False if task not found

    Behavior:
        - Pending (False) → Completed (True)
        - Completed (True) → Pending (False)
        - Mutates task in place

    Example:
        >>> task = add_task("Task", "Description")
        >>> task.completed
        False
        >>> mark_complete(task.id)
        True
        >>> task.completed
        True
        >>> # Toggle back
        >>> mark_complete(task.id)
        True
        >>> task.completed
        False
        >>> # Invalid ID
        >>> mark_complete(999)
        False
    """
    task = find_task_by_id(task_id)
    if task is None:
        return False

    # Toggle completed status
    task.completed = not task.completed
    return True


def update_task(
    task_id: int,
    title: Optional[str],
    description: Optional[str]
) -> bool:
    """Update task title and/or description.

    Args:
        task_id: ID of task to update
        title: New title (None to keep current, empty string invalid)
        description: New description (None to keep current, empty ok)

    Returns:
        True if updated, False if task not found or validation fails

    Validation:
        - Task ID must exist
        - If title provided, must be non-empty after strip
        - If description provided, can be empty
        - None values keep current field value

    Example:
        >>> task = add_task("Old Title", "Old Desc")
        >>> # Update title only
        >>> update_task(task.id, "New Title", None)
        True
        >>> task.title
        'New Title'
        >>> task.description
        'Old Desc'
        >>> # Update description only
        >>> update_task(task.id, None, "New Desc")
        True
        >>> # Update both
        >>> update_task(task.id, "Both", "Changed")
        True
        >>> # Empty title fails
        >>> update_task(task.id, "", "Desc")
        False
        >>> # Invalid ID fails
        >>> update_task(999, "Title", "Desc")
        False
    """
    task = find_task_by_id(task_id)
    if task is None:
        return False

    # Validate and update title if provided
    if title is not None:
        if not title.strip():
            return False
        task.title = title.strip()

    # Update description if provided
    if description is not None:
        task.description = description.strip()

    return True


def delete_task(task_id: int) -> bool:
    """Delete a task by ID.

    Args:
        task_id: ID of task to delete

    Returns:
        True if deleted, False if not found

    Note:
        Task ID is never reused after deletion.
        The storage layer's ID counter continues incrementing.

    Example:
        >>> task = add_task("Task", "Desc")
        >>> task_id = task.id
        >>> delete_task(task_id)
        True
        >>> find_task_by_id(task_id)
        None
        >>> # ID not reused
        >>> new_task = add_task("New", "Task")
        >>> new_task.id > task_id
        True
        >>> # Invalid ID
        >>> delete_task(999)
        False
    """
    return remove_task(task_id)
