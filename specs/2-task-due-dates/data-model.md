# Data Model: Task Due Dates

**Created**: 2026-01-15
**Status**: Complete
**Feature**: [spec.md](./spec.md)

## Overview

This document defines the data model changes required to support due dates on tasks. The changes extend the existing Task entity without breaking backward compatibility.

---

## Entity Changes

### Task (Extended)

**Table Name**: `tasks`

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | - | Unique task identifier |
| user_id | VARCHAR(255) | FOREIGN KEY → users.id, INDEX, NOT NULL | - | Owner's user ID |
| title | VARCHAR(200) | NOT NULL | - | Task title (1-200 chars) |
| description | TEXT | NULLABLE | NULL | Optional description (max 1000 chars) |
| completed | BOOLEAN | NOT NULL | FALSE | Completion status |
| **due_at** | TIMESTAMPTZ | NULLABLE, INDEX | NULL | **NEW**: Due date/time (UTC) |
| created_at | TIMESTAMPTZ | NOT NULL | NOW() | Creation timestamp (UTC) |
| updated_at | TIMESTAMPTZ | NOT NULL | NOW() | Last modification timestamp (UTC) |

**New Index**:
```sql
CREATE INDEX idx_tasks_due_at ON tasks(due_at);
```

---

## SQLModel Definition

```python
# backend/models.py - Updated Task model

from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class Task(SQLModel, table=True):
    """
    Task model for todo items with optional due date.

    Attributes:
        id: Auto-incrementing integer identifier
        user_id: Owner's user ID (foreign key to users.id, indexed)
        title: Task title (1-200 characters, required)
        description: Optional task description (max 1000 characters)
        completed: Completion status (default False)
        due_at: Optional due date/time (stored as UTC, nullable)
        created_at: Task creation timestamp (UTC)
        updated_at: Last modification timestamp (UTC)
    """
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False, index=True)
    due_at: Optional[datetime] = Field(default=None, index=True)  # NEW
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

---

## Pydantic Schemas

### TaskCreateRequest (Updated)

```python
class TaskCreateRequest(BaseModel):
    """Request body for creating a new task."""
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Task title (required, 1-200 characters)"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=1000,
        description="Optional task description (max 1000 characters)"
    )
    due_at: Optional[datetime] = Field(
        default=None,
        description="Optional due date/time (ISO 8601 format, stored as UTC)"
    )
```

### TaskUpdateRequest (Updated)

```python
class TaskUpdateRequest(BaseModel):
    """Request body for updating an existing task."""
    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="Updated title"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=1000,
        description="Updated description"
    )
    due_at: Optional[datetime] = Field(
        default=None,
        description="Updated due date/time (ISO 8601 format, null to clear)"
    )
```

### TaskResponse (Updated)

```python
class TaskResponse(BaseModel):
    """Response body for task operations."""
    id: int = Field(..., description="Task ID")
    user_id: str = Field(..., description="Owner's user ID")
    title: str = Field(..., description="Task title")
    description: Optional[str] = Field(default=None, description="Task description")
    completed: bool = Field(..., description="Completion status")
    due_at: Optional[datetime] = Field(default=None, description="Due date/time (UTC)")
    created_at: datetime = Field(..., description="Creation timestamp (UTC)")
    updated_at: datetime = Field(..., description="Last update timestamp (UTC)")

    class Config:
        from_attributes = True
```

---

## TypeScript Interface

```typescript
// frontend/lib/types.ts - Updated Task interface

export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  due_at: string | null;  // ISO 8601 timestamp or null
  created_at: string;     // ISO 8601 timestamp
  updated_at: string;     // ISO 8601 timestamp
}

export interface TaskCreateRequest {
  title: string;
  description?: string;
  due_at?: string;  // ISO 8601 timestamp or undefined
}

export interface TaskUpdateRequest {
  title?: string;
  description?: string;
  due_at?: string | null;  // ISO 8601 timestamp, null to clear, undefined to keep
}
```

---

## Computed Values (Frontend Only)

The following are computed at display time, not stored in the database:

### DueDateDisplayInfo

```typescript
interface DueDateDisplayInfo {
  text: string;           // "Today at 5:00 PM", "Overdue 2 days", "In 5 days"
  colorClass: string;     // Tailwind CSS class for text color
  bgClass: string;        // Tailwind CSS class for background
  isOverdue: boolean;     // Quick check for styling
}
```

### Computation Logic

```typescript
function getDueDateDisplay(dueAt: string | null): DueDateDisplayInfo | null {
  if (!dueAt) return null;

  const dueDate = new Date(dueAt);
  const now = new Date();

  if (isPast(dueDate) && !isToday(dueDate)) {
    return {
      text: `Overdue ${formatDistanceToNow(dueDate)}`,
      colorClass: 'text-red-600',
      bgClass: 'bg-red-50',
      isOverdue: true
    };
  }

  if (isToday(dueDate)) {
    return {
      text: `Today at ${format(dueDate, 'h:mm a')}`,
      colorClass: 'text-amber-600',
      bgClass: 'bg-amber-50',
      isOverdue: false
    };
  }

  if (isTomorrow(dueDate)) {
    return {
      text: `Tomorrow at ${format(dueDate, 'h:mm a')}`,
      colorClass: 'text-blue-600',
      bgClass: 'bg-blue-50',
      isOverdue: false
    };
  }

  const daysUntil = differenceInDays(dueDate, now);
  if (daysUntil <= 30) {
    return {
      text: `In ${daysUntil} days`,
      colorClass: 'text-gray-500',
      bgClass: '',
      isOverdue: false
    };
  }

  return {
    text: format(dueDate, 'MMM d'),
    colorClass: 'text-gray-500',
    bgClass: '',
    isOverdue: false
  };
}
```

---

## Validation Rules

### Backend Validation

1. **due_at format**: Must be valid ISO 8601 datetime if provided
2. **due_at range**: No restriction on past dates (allows creating overdue tasks)
3. **due_at timezone**: Accepted in any timezone, stored as UTC
4. **Nullable**: Both `null` and omission are valid (no due date)

### Frontend Validation

1. **Picker constraints**: Calendar shows past dates (for editing existing tasks)
2. **Time format**: 24-hour or 12-hour based on date-fns locale
3. **Clear button**: Allows removing due date from existing tasks

---

## Migration Notes

### Automatic Migration (SQLModel)

SQLModel's `create_all()` will add the new column:
- Column is nullable, no default value conflicts
- Existing tasks remain valid with `due_at = NULL`

### Manual Migration (Production)

```sql
-- If needed for production deployment
ALTER TABLE tasks ADD COLUMN due_at TIMESTAMPTZ NULL;
CREATE INDEX idx_tasks_due_at ON tasks(due_at);
```

---

## Backward Compatibility

| Aspect | Status | Notes |
|--------|--------|-------|
| Existing tasks | Compatible | `due_at` defaults to NULL |
| Existing API calls | Compatible | `due_at` is optional in requests |
| Existing frontend | Compatible | Will show tasks without due dates |
| Database schema | Compatible | Additive change only |
