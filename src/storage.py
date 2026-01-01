"""In-memory storage layer for the Polished CLI Todo application.

This module provides functions for managing tasks in memory without persistence.
All data is lost when the application exits (Phase I design).
"""

from typing import Optional

from models import Task

# Module-level storage (private)
_tasks: list[Task] = []
_next_id: int = 1


def get_next_id() -> int:
    """Get next available task ID and increment counter.

    Returns:
        Unique task ID (never reused, even after deletion)

    Example:
        >>> id1 = get_next_id()  # Returns 1, _next_id becomes 2
        >>> id2 = get_next_id()  # Returns 2, _next_id becomes 3
        >>> # Even after deleting task 1, next ID is still 3
    """
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id


def get_all_tasks() -> list[Task]:
    """Retrieve all tasks.

    Returns:
        Copy of task list (prevents external mutation)

    Example:
        >>> tasks = get_all_tasks()
        >>> len(tasks)
        3
    """
    return _tasks.copy()


def add_task_to_storage(task: Task) -> None:
    """Add a task to storage.

    Args:
        task: Task object to add (must have unique ID)

    Example:
        >>> from datetime import datetime
        >>> task = Task(
        ...     id=1,
        ...     title="Test",
        ...     description="",
        ...     created_at=datetime.now()
        ... )
        >>> add_task_to_storage(task)
        >>> len(get_all_tasks())
        1
    """
    _tasks.append(task)


def find_task_by_id(task_id: int) -> Optional[Task]:
    """Find a task by ID.

    Args:
        task_id: ID to search for

    Returns:
        Task if found, None otherwise

    Example:
        >>> task = find_task_by_id(1)
        >>> if task:
        ...     print(task.title)
        ... else:
        ...     print("Not found")
        Test
    """
    for task in _tasks:
        if task.id == task_id:
            return task
    return None


def remove_task(task_id: int) -> bool:
    """Remove a task by ID.

    Args:
        task_id: ID of task to remove

    Returns:
        True if removed, False if not found

    Note:
        ID is never reused after deletion. The _next_id counter
        is NOT decremented.

    Example:
        >>> remove_task(1)
        True
        >>> remove_task(999)
        False
    """
    task = find_task_by_id(task_id)
    if task is None:
        return False
    _tasks.remove(task)
    return True  # Note: _next_id NOT decremented
