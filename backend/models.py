"""
SQLModel database models for Todo Web Application

Defines User and Task entities per data-model.md specification.
"""

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    """
    User model for authentication and task ownership.

    Attributes:
        id: Unique identifier (UUID format string)
        email: User's email address (unique, indexed)
        name: User's display name (1-100 characters)
        password_hash: Bcrypt hash of password (never exposed in API)
        created_at: Account creation timestamp (UTC)
        updated_at: Last modification timestamp (UTC)
    """
    __tablename__ = "users"

    id: str = Field(primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    name: str = Field(max_length=100)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class Task(SQLModel, table=True):
    """
    Task model for todo items.

    Attributes:
        id: Auto-incrementing integer identifier
        user_id: Owner's user ID (foreign key to users.id, indexed)
        title: Task title (1-200 characters, required)
        description: Optional task description (max 1000 characters)
        completed: Completion status (default False)
        due_at: Optional due date/time (stored as UTC, nullable)
        priority: Task priority 1-4 (1=highest/P1, 4=lowest/P4, default 4)
        created_at: Task creation timestamp (UTC)
        updated_at: Last modification timestamp (UTC)
    """
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False, index=True)
    due_at: Optional[datetime] = Field(default=None, index=True)
    priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
