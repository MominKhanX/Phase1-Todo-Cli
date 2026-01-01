# Data Model: Polished CLI Todo Application

**Feature**: 001-polished-cli-todo
**Date**: 2026-01-01
**Purpose**: Define data structures, storage patterns, and entity relationships

## Entities

### Task

**Purpose**: Represents a single todo item with metadata and completion status.

**Attributes**:

| Field | Type | Required | Default | Constraints | Description |
|-------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes | Auto-generated | Positive integer, unique, never reused | Sequential task identifier starting from 1 |
| `title` | `str` | Yes | N/A | Non-empty after strip() | Task title/summary |
| `description` | `str` | No | `""` (empty string) | None | Optional detailed description |
| `completed` | `bool` | Yes | `False` | None | Completion status (True = done, False = pending) |
| `created_at` | `datetime` | Yes | Auto-generated | None | UTC timestamp when task was created |

**Validation Rules**:
1. `id` must be positive integer (>= 1)
2. `id` must be unique within task collection
3. `id` is never reused after task deletion (IDs increment continuously)
4. `title` must be non-empty after whitespace stripping
5. `title` and `description` have leading/trailing whitespace stripped before storage
6. `description` can be empty string (not required)
7. `completed` defaults to `False` for new tasks
8. `created_at` is auto-generated at task creation time (not modifiable by user)

**State Transitions**:
```
[Created] ---> completed=False (Pending)
              |
              v (mark_complete)
          completed=True (Completed)
              |
              v (mark_complete again)
          completed=False (Pending)
```

**Operations**:
- **Create**: Set id (next available), title, description, completed=False, created_at=now
- **Read**: Retrieve by id or get all tasks
- **Update**: Modify title and/or description (id, completed, created_at immutable via update)
- **Delete**: Remove from storage (id never reused)
- **Toggle Complete**: Flip completed status (True ↔ False)

**Implementation** (`src/models.py`):
```python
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
        >>> task = Task(
        ...     id=1,
        ...     title="Complete hackathon project",
        ...     description="Finish all 5 basic features",
        ...     completed=False
        ... )
        >>> print(task.title)
        Complete hackathon project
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
```

**Rationale for Dataclass**:
- Built-in Python 3.7+ (no external dependency)
- Automatic `__init__`, `__repr__`, `__eq__` generation
- Type hints integration
- `field(default_factory=datetime.now)` ensures unique timestamp per instance
- Prepares for Phase II migration to SQLModel (similar syntax)

---

## Storage Layer

### In-Memory List Storage

**Purpose**: Manage task collection and ID generation without persistence.

**Data Structures**:

```python
# Module-level state (private to storage.py)
_tasks: List[Task] = []      # Master task list
_next_id: int = 1            # Next available ID (never decrements)
```

**Invariants**:
1. `_tasks` contains unique Task objects (no duplicate IDs)
2. `_next_id` always greater than any existing task ID
3. `_next_id` never decrements (even after deletions)
4. Task IDs in `_tasks` may have gaps (e.g., [1, 2, 4, 5] if #3 deleted)

**Access Patterns**:

| Operation | Pattern | Time Complexity |
|-----------|---------|-----------------|
| Get all tasks | Iterate entire list | O(n) |
| Find by ID | Linear search | O(n) |
| Add task | Append to end | O(1) |
| Delete task | Find + remove | O(n) |
| Get next ID | Read counter, increment | O(1) |

**Implementation** (`src/storage.py`):
```python
from typing import List, Optional
from models import Task

# Module-level storage (private)
_tasks: List[Task] = []
_next_id: int = 1

def get_next_id() -> int:
    """Get next available task ID and increment counter.

    Returns:
        Unique task ID (never reused)

    Example:
        >>> id1 = get_next_id()  # Returns 1, _next_id becomes 2
        >>> id2 = get_next_id()  # Returns 2, _next_id becomes 3
    """
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id

def get_all_tasks() -> List[Task]:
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
        >>> task = Task(id=1, title="Test", description="")
        >>> add_task_to_storage(task)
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
        >>> print(task.title if task else "Not found")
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
        ID is never reused after deletion.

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
```

**Why List Instead of Dict**:
- Sufficient performance for <50 tasks (O(n) search negligible)
- Preserves insertion order for natural display
- Simpler implementation (no key management)
- Follows YAGNI principle
- O(1) dict lookup premature optimization for this scale

**Migration Path to Phase II**:
```python
# Phase I: In-memory list
_tasks: List[Task] = []

# Phase II: Database ORM (replace functions with queries)
def get_all_tasks(user_id: str) -> List[Task]:
    return session.query(Task).filter_by(user_id=user_id).all()
```

---

## Data Flow

### Create Task Flow

```
User Input (main.py)
    |
    v
Input Validation (main.py)
- Check title non-empty
- Check not cancelled
    |
    v
Business Logic (operations.py: add_task)
- Generate ID (storage.get_next_id)
- Create Task object
- Add to storage (storage.add_task_to_storage)
    |
    v
Storage Layer (storage.py)
- Append to _tasks list
- Increment _next_id
    |
    v
Return Task object
    |
    v
Display Success (ui.py)
```

### Read Task Flow

```
User Input (main.py)
- Select "View Tasks"
    |
    v
Business Logic (operations.py: view_tasks)
- Retrieve all tasks (storage.get_all_tasks)
    |
    v
Storage Layer (storage.py)
- Return copy of _tasks list
    |
    v
Display Tasks (ui.py: display_tasks)
- Create Rich Table
- Add rows with formatting
- Print to console
```

### Update Task Flow

```
User Input (main.py)
- Enter task ID
- Enter new title/description
    |
    v
Input Validation (main.py)
- Check ID numeric
- Check title non-empty
- Check not cancelled
    |
    v
Business Logic (operations.py: update_task)
- Find task (storage.find_task_by_id)
- Return None if not found
- Validate new title
- Update task fields (mutate in-place)
    |
    v
Return updated Task
    |
    v
Display Before/After (ui.py)
```

### Delete Task Flow

```
User Input (main.py)
- Enter task ID
- Confirm deletion (y/n)
    |
    v
Input Validation (main.py)
- Check ID numeric
- Check not cancelled
    |
    v
Display Task (ui.py)
- Show task to be deleted
    |
    v
Confirm (main.py)
- Get y/n input
    |
    v
Business Logic (operations.py: delete_task)
- Remove task (storage.remove_task)
    |
    v
Storage Layer (storage.py)
- Find task by ID
- Remove from _tasks list
- ID NOT reused (_next_id unchanged)
    |
    v
Return success boolean
    |
    v
Display Success (ui.py)
```

### Mark Complete Flow

```
User Input (main.py)
- Enter task ID
    |
    v
Business Logic (operations.py: mark_complete)
- Find task (storage.find_task_by_id)
- Return None if not found
- Toggle completed status (mutate in-place)
    |
    v
Return updated Task
    |
    v
Display Success (ui.py)
- Show status change (⭕→✅ or ✅→⭕)
```

---

## Constraints and Assumptions

### Constraints

1. **In-Memory Only**: All data lost on application exit (no persistence)
2. **Single User**: No user_id or authentication (Phase I scope)
3. **Sequential IDs**: IDs start at 1, increment continuously, never reused
4. **No Sorting**: Tasks displayed in creation order (list order)
5. **No Filtering**: All tasks shown together (completed + pending)
6. **UTF-8 Encoding**: Supports emojis and Unicode in title/description

### Assumptions

1. **Task Count**: Optimized for <50 tasks (guaranteed formatting)
2. **Title Length**: No hard limit (Rich library handles wrapping/truncation)
3. **Description Length**: No hard limit (best-effort display)
4. **Datetime Format**: UTC timestamps, displayed in local timezone
5. **Concurrent Access**: Not applicable (single-threaded CLI)
6. **Data Integrity**: No need for transactions (in-memory, single operation)

### Phase II Migration Considerations

**What Changes**:
- Storage: List → PostgreSQL database
- Task model: Add `user_id` foreign key
- Operations: Add user_id filtering to all queries
- IDs: Database auto-increment instead of manual counter
- Persistence: Data survives restarts

**What Stays**:
- Task structure (id, title, description, completed, created_at)
- Validation rules (non-empty title)
- ID behavior (sequential, never reused)
- Operations interface (add, view, update, delete, mark_complete)

**Migration Path**:
```python
# Phase I
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    # ...

# Phase II
from sqlmodel import SQLModel, Field

class Task(SQLModel, table=True):
    id: int = Field(primary_key=True)
    user_id: str = Field(foreign_key="users.id")
    title: str
    # ...
```

---

## Entity Relationship Diagram

```
┌─────────────────────────────────────┐
│             Task                    │
├─────────────────────────────────────┤
│ id: int (PK)                        │
│ title: str                          │
│ description: str                    │
│ completed: bool                     │
│ created_at: datetime                │
└─────────────────────────────────────┘

No relationships in Phase I (single entity)

Phase II Preview:
┌────────────┐      ┌───────────────┐
│   User     │      │    Task       │
├────────────┤      ├───────────────┤
│ id (PK)    │◄─────│ user_id (FK)  │
│ email      │  1:N │ id (PK)       │
│ name       │      │ title         │
└────────────┘      │ ...           │
                    └───────────────┘
```

---

## Validation Rules Summary

**Creation Validation**:
- [x] Title must be non-empty after stripping
- [x] Description can be empty
- [x] ID auto-generated (positive integer)
- [x] Completed defaults to False
- [x] Created_at auto-generated (current UTC time)

**Update Validation**:
- [x] Task ID must exist
- [x] New title must be non-empty after stripping
- [x] New description can be empty
- [x] ID, completed, created_at NOT modifiable via update

**Delete Validation**:
- [x] Task ID must exist
- [x] Confirmation required (y/n)
- [x] ID never reused after deletion

**Mark Complete Validation**:
- [x] Task ID must exist
- [x] Status toggles (True ↔ False)

**Display Validation**:
- [x] Empty list shows helpful message
- [x] Status icon: ✅ for completed, ⭕ for pending
- [x] Color: green for completed, yellow for pending
- [x] Table columns: ID, Status, Title, Description, Created

---

## Test Data Examples

**Sample Tasks**:
```python
task1 = Task(
    id=1,
    title="Complete Phase I hackathon submission",
    description="Implement all 5 basic CRUD operations with Rich UI",
    completed=False,
    created_at=datetime(2026, 1, 1, 10, 0, 0)
)

task2 = Task(
    id=2,
    title="Prepare demo video",
    description="Record <90 second demo showing all features",
    completed=True,
    created_at=datetime(2026, 1, 1, 11, 30, 0)
)

task3 = Task(
    id=3,
    title="Review PEP 8 compliance",
    description="",  # Empty description allowed
    completed=False,
    created_at=datetime(2026, 1, 1, 12, 15, 0)
)
```

**Expected Display**:
```
┌────┬──────────┬─────────────────────────────────┬─────────────────────────────────────┬─────────────────────┐
│ ID │ Status   │ Title                           │ Description                         │ Created             │
├────┼──────────┼─────────────────────────────────┼─────────────────────────────────────┼─────────────────────┤
│  1 │ ⭕ Pending│ Complete Phase I hackathon...   │ Implement all 5 basic CRUD...       │ 2026-01-01 10:00    │
│  2 │ ✅ Done   │ Prepare demo video              │ Record <90 second demo showing...   │ 2026-01-01 11:30    │
│  3 │ ⭕ Pending│ Review PEP 8 compliance         │                                     │ 2026-01-01 12:15    │
└────┴──────────┴─────────────────────────────────┴─────────────────────────────────────┴─────────────────────┘
```

---

## Summary

**Data Model Complete**:
- ✅ Task entity defined with 5 attributes
- ✅ Validation rules specified
- ✅ Storage layer designed (in-memory list)
- ✅ ID generation strategy documented (sequential, never reused)
- ✅ Data flow diagrams for all operations
- ✅ Migration path to Phase II identified

**Ready for Implementation**:
All data structures, validation rules, and storage patterns fully specified. Ready to generate tasks and implement code from this model.

**Next Step**: Create `quickstart.md` with setup and running instructions.
