"""Data models for the Polished CLI Todo application.

This module defines the Task entity used throughout the application.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a todo task.

    Attributes:
        id: Unique integer identifier (never reused after deletion)
        title: Task title (required, non-empty)
        description: Optional task description (can be empty)
        completed: Completion status (default: False for new tasks)
        created_at: Timestamp when task was created (auto-generated)

    Example:
        >>> from datetime import datetime
        >>> task = Task(
        ...     id=1,
        ...     title="Complete hackathon project",
        ...     description="Finish all 5 basic features",
        ...     completed=False,
        ...     created_at=datetime.now()
        ... )
        >>> print(task.title)
        Complete hackathon project
        >>> task.completed = True
        >>> print(task.completed)
        True
    """

    id: int
    title: str
    description: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate task fields after initialization.

        Raises:
            ValueError: If title is empty after stripping whitespace
        """
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")

        # Normalize whitespace
        self.title = self.title.strip()
        self.description = self.description.strip()
