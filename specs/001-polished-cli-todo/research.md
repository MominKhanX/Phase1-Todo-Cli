# Research: Polished CLI Todo Application

**Date**: 2026-01-01
**Feature**: 001-polished-cli-todo
**Purpose**: Technical research for implementation decisions and best practices

## Rich Library - Terminal UI Framework

### Decision: Use Rich library for all terminal formatting

**Rationale**:
- Declarative API for tables, panels, and styled text
- Cross-platform compatibility (Windows, macOS, Linux)
- Built-in support for emojis and Unicode
- Automatic terminal size detection and wrapping
- Professional-looking output with minimal code

### Rich Library Patterns

**Console Singleton Pattern**:
```python
# ui.py - Create once, use throughout module
from rich.console import Console
console = Console()

# Usage
console.print("[green]Success message[/green]")
```

**Benefit**: Single console instance maintains consistent styling and state across all UI operations.

**Table Component for Task Lists**:
```python
from rich.table import Table

def display_tasks(tasks: List[Task]) -> None:
    table = Table(
        title="📋 Your Tasks",
        show_header=True,
        header_style="bold magenta",
        border_style="cyan"
    )

    table.add_column("ID", style="cyan", width=6, justify="right")
    table.add_column("Status", width=10, justify="center")
    table.add_column("Title", style="white", width=30)
    table.add_column("Description", style="dim", width=40)
    table.add_column("Created", style="dim", width=20)

    for task in tasks:
        status = "[green]✅ Done[/green]" if task.completed else "[yellow]⭕ Pending[/yellow]"
        title_style = "[green]" if task.completed else "[yellow]"

        table.add_row(
            str(task.id),
            status,
            f"{title_style}{task.title}[/{title_style.strip('[]')}]",
            task.description,
            task.created_at.strftime("%Y-%m-%d %H:%M")
        )

    console.print(table)
```

**Benefits**:
- Automatic column alignment and wrapping
- Border styling without manual box-drawing characters
- Color support with simple markup syntax
- Responsive to terminal width

**Panel Component for Sections**:
```python
from rich.panel import Panel

def display_before_after(old_task: Task, new_task: Task) -> None:
    before_content = f"[yellow]Title:[/yellow] {old_task.title}\n[yellow]Description:[/yellow] {old_task.description}"
    after_content = f"[green]Title:[/green] {new_task.title}\n[green]Description:[/green] {new_task.description}"

    before_panel = Panel(
        before_content,
        title="📝 Before",
        border_style="yellow",
        padding=(1, 2)
    )

    after_panel = Panel(
        after_content,
        title="✅ After",
        border_style="green",
        padding=(1, 2)
    )

    console.print(before_panel)
    console.print(after_panel)
```

**Benefits**:
- Visual separation of content sections
- Customizable borders and titles
- Padding control for readability

**Style Markup for Inline Formatting**:
```python
# Supported styles in Rich markup
console.print("[bold]Bold text[/bold]")
console.print("[italic]Italic text[/italic]")
console.print("[green]Green text[/green]")
console.print("[red on white]Red on white background[/red on white]")
console.print("[link=https://example.com]Clickable link[/link]")

# Combined styles
console.print("[bold green]✅ Success![/bold green]")
console.print("[bold red]❌ Error occurred[/bold red]")
console.print("[bold yellow]⚠️  Warning message[/bold yellow]")
```

**Color Scheme for Application**:
- **Green**: Success messages, completed tasks, confirmations
- **Red**: Error messages, validation failures, critical warnings
- **Yellow**: Warnings, pending tasks, informational messages
- **Cyan**: Headers, IDs, structural elements
- **Magenta**: Titles, emphasis
- **Dim/Gray**: Timestamps, secondary information

**ASCII Art Banner**:
```python
def display_welcome() -> None:
    banner = """
[bold cyan]
╔════════════════════════════════════════════╗
║                                            ║
║        📋 POLISHED TODO CLI APP 📋         ║
║                                            ║
║     Beautiful Terminal Task Management     ║
║                                            ║
╚════════════════════════════════════════════╝
[/bold cyan]
"""
    console.print(banner)
    console.print("[dim]Press Ctrl+C to exit anytime[/dim]\n")
```

**Emoji Support**:
Rich automatically handles emoji rendering across platforms:
- ✅ (Check Mark Button) - Completed tasks
- ⭕ (Hollow Red Circle) - Pending tasks
- ✏️ (Pencil) - Update operation
- 🗑️ (Wastebasket) - Delete operation
- 📋 (Clipboard) - View operation
- ❌ (Cross Mark) - Exit/Cancel

**Table Wrapping and Truncation**:
```python
# Automatic wrapping based on terminal width
table.add_column("Description", width=40, overflow="fold")  # Wrap long text
table.add_column("Title", width=30, overflow="ellipsis")  # Truncate with ...

# No width specified - auto-adjust to terminal
table.add_column("Dynamic", overflow="fold")
```

**Alternatives Considered**:
- **Click** - Great for CLI arguments, but focused on command parsing not formatting
- **Colorama** - Cross-platform colors, but manual ANSI codes and no tables
- **Texttable** - Simple tables, but no colors or rich formatting
- **Blessed** - Full terminal control, but overkill for simple CLI

**Selected Rich because**:
- Best balance of features and simplicity
- Declarative API matches spec-driven approach
- Active maintenance and excellent documentation
- Hackathon judges will appreciate polished output

---

## PEP 8 Style Guidelines

### Decision: Strict PEP 8 compliance with type hints and docstrings

**Rationale**:
- Constitution requirement (§154-167)
- Hackathon judging criterion (FR-017, SC-008)
- Enables better code generation by Claude Code
- Improves maintainability for future phases

### Key PEP 8 Rules for This Project

**Naming Conventions**:
- **Modules**: lowercase_with_underscores.py (`models.py`, `storage.py`)
- **Functions**: lowercase_with_underscores (`add_task()`, `display_menu()`)
- **Variables**: lowercase_with_underscores (`task_id`, `next_id`)
- **Classes**: CapitalizedWords (`Task`, `Console`)
- **Constants**: UPPERCASE_WITH_UNDERSCORES (`MAX_TITLE_LENGTH`, `DEFAULT_STATUS`)

**Type Hints** (Python 3.13+):
```python
from typing import List, Optional  # Use for compatibility
# Python 3.9+ allows built-in types
from datetime import datetime

def add_task(title: str, description: str) -> Optional[Task]:
    """Create a new task."""
    pass

def get_all_tasks() -> List[Task]:
    """Retrieve all tasks from storage."""
    pass

def is_cancel(user_input: str) -> bool:
    """Check if user input is a cancellation keyword."""
    return user_input.lower() in ("cancel", "back")
```

**Docstring Format** (Google Style):
```python
def update_task(task_id: int, title: str, description: str) -> Optional[Task]:
    """Update an existing task's title and description.

    Args:
        task_id: ID of the task to update
        title: New title (must be non-empty)
        description: New description (can be empty)

    Returns:
        Updated Task object if successful, None if task not found or validation fails.

    Example:
        >>> task = update_task(1, "New Title", "New Description")
        >>> print(task.title)
        New Title
    """
    if not title.strip():
        return None

    task = find_task_by_id(task_id)
    if task is None:
        return None

    task.title = title
    task.description = description
    return task
```

**Import Organization**:
```python
# Standard library imports (alphabetical)
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

# Third-party imports (alphabetical)
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Local imports (alphabetical)
from models import Task
from storage import add_task_to_storage, find_task_by_id
```

**Line Length**: Maximum 79 characters (88 for Black compatibility)
```python
# Good - under 79 characters
def create_task(title: str, desc: str) -> Task:
    return Task(id=get_next_id(), title=title, description=desc)

# Bad - over 79 characters, split required
def create_task_with_long_parameters(task_title: str, task_description: str, task_priority: str) -> Task:
    return Task(id=get_next_id(), title=task_title, description=task_description, priority=task_priority)

# Good - split properly
def create_task_with_long_parameters(
    task_title: str,
    task_description: str,
    task_priority: str
) -> Task:
    return Task(
        id=get_next_id(),
        title=task_title,
        description=task_description,
        priority=task_priority
    )
```

**Indentation**: 4 spaces (never tabs)
**Blank Lines**: 2 between top-level definitions, 1 between methods

**Linting Tools**:
```bash
# Install linters
uv pip install ruff flake8 mypy

# Run checks
ruff check src/          # Fast linter (recommended)
flake8 src/              # Classic linter
mypy src/                # Type checking
```

**ruff.toml Configuration**:
```toml
line-length = 79
target-version = "py313"

[lint]
select = ["E", "F", "W", "I", "D"]  # Error, Flake8, Warning, Import, Docstring
ignore = ["D203", "D213"]  # Conflicting docstring rules

[lint.pydocstyle]
convention = "google"
```

---

## In-Memory Storage Patterns

### Decision: Module-level list with function-based access

**Rationale**:
- Simplest approach for Phase I
- No class overhead for single data structure
- Functions provide controlled access
- Prepares for Phase II refactor to database ORM

### Storage Module Pattern

```python
# storage.py
from typing import List, Optional
from models import Task

# Module-level state (private)
_tasks: List[Task] = []
_next_id: int = 1

def get_next_id() -> int:
    """Get next available task ID and increment counter."""
    global _next_id
    current_id = _next_id
    _next_id += 1
    return current_id

def get_all_tasks() -> List[Task]:
    """Retrieve all tasks."""
    return _tasks.copy()  # Return copy to prevent external mutation

def add_task_to_storage(task: Task) -> None:
    """Add a task to storage."""
    _tasks.append(task)

def find_task_by_id(task_id: int) -> Optional[Task]:
    """Find a task by ID.

    Args:
        task_id: ID to search for

    Returns:
        Task if found, None otherwise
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
    """
    task = find_task_by_id(task_id)
    if task is None:
        return False
    _tasks.remove(task)
    return True
```

**Benefits**:
- Global state managed through functions (controlled access)
- `get_all_tasks()` returns copy to prevent external mutation
- Clear migration path to database in Phase II (replace functions with DB queries)
- No class boilerplate for single collection

**Alternative Rejected: Class-Based Storage**
```python
class TaskStorage:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id: int = 1

    # ... methods
```

Rejected because:
- Unnecessary abstraction for single global collection
- Requires passing storage instance to all operations
- No benefit until Phase II with multiple collections/connections

---

## Python Dataclasses for Models

### Decision: Use @dataclass for Task model

**Rationale**:
- Built-in Python 3.7+ (no external dependency)
- Automatic `__init__`, `__repr__`, `__eq__` generation
- Type hints integrated
- `field()` for default factories (datetime generation)
- Prepares for Phase II: SQLModel uses similar syntax

### Task Model Pattern

```python
# models.py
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
    """
    id: int
    title: str
    description: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate task fields after initialization."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
```

**Benefits**:
- Clean syntax: `task = Task(id=1, title="Buy milk", description="From store")`
- Automatic `__repr__`: `Task(id=1, title='Buy milk', description='From store', completed=False, ...)`
- Equality comparison: `task1 == task2` compares all fields
- `field(default_factory=datetime.now)` generates timestamp per instance (not at definition time)

**Alternative Rejected: NamedTuple**
```python
from typing import NamedTuple

class Task(NamedTuple):
    id: int
    title: str
    # ...
```

Rejected because:
- Immutable (can't toggle `completed` status)
- No default values support
- Less readable field definitions

**Alternative Rejected: Regular Class**
```python
class Task:
    def __init__(self, id: int, title: str, ...):
        self.id = id
        self.title = title
        # ... manual __init__, __repr__, __eq__
```

Rejected because:
- Boilerplate code for `__init__`, `__repr__`, `__eq__`
- Dataclass provides same functionality with less code

---

## Error Handling Strategy

### Decision: Return None/False for operation failures, display errors in main.py

**Rationale**:
- Explicit control flow (easier to demo and debug)
- Separation of concerns (operations return status, UI handles display)
- Simpler than exception handling for Phase I
- Aligns with progressive complexity principle

### Pattern

```python
# operations.py
def add_task(title: str, description: str) -> Optional[Task]:
    """Create a new task.

    Returns:
        Task object if successful, None if validation fails (empty title)
    """
    if not title.strip():
        return None  # Validation failure

    task = Task(
        id=get_next_id(),
        title=title.strip(),
        description=description.strip(),
        completed=False
    )
    add_task_to_storage(task)
    return task

# main.py
def handle_add_task() -> None:
    """Handle add task user interaction."""
    title = input("Enter task title (or 'cancel' to abort): ").strip()
    if is_cancel(title):
        ui.display_warning("Operation cancelled")
        return

    description = input("Enter description (optional, or 'cancel'): ").strip()
    if is_cancel(description):
        ui.display_warning("Operation cancelled")
        return

    task = operations.add_task(title, description)
    if task is None:
        ui.display_error("Task title cannot be empty. Please try again.")
        return

    ui.display_success(f"✅ Task #{task.id} created: {task.title}")
```

**Benefits**:
- Clear failure indicators (`None`, `False`)
- UI layer decides how to display errors
- Easy to test (check return value)
- No try/except blocks needed

**Alternative Considered: Exceptions**
```python
class ValidationError(Exception):
    pass

def add_task(title: str, description: str) -> Task:
    if not title.strip():
        raise ValidationError("Title cannot be empty")
    # ...

# main.py
try:
    task = operations.add_task(title, description)
except ValidationError as e:
    ui.display_error(str(e))
```

Deferred to Phase II because:
- More Pythonic, but adds complexity for demo
- Requires exception types and handling
- Harder to follow in short demo video

---

## Input Validation and Cancellation

### Decision: Keyword-based cancellation with case-insensitive matching

**Rationale**:
- Matches spec clarification (Q3)
- User-friendly (discoverable through hints)
- Explicit intent (no ambiguity with Ctrl+C)

### Pattern

```python
# main.py
def is_cancel(user_input: str) -> bool:
    """Check if user input is a cancellation keyword.

    Args:
        user_input: Raw user input string

    Returns:
        True if input is 'cancel' or 'back' (case-insensitive)
    """
    return user_input.lower() in ("cancel", "back")

def get_input_with_cancel(prompt: str) -> Optional[str]:
    """Get user input with cancellation support.

    Args:
        prompt: Prompt to display (will append cancel hint)

    Returns:
        User input string, or None if cancelled
    """
    full_prompt = f"{prompt} (or type 'cancel' to abort): "
    user_input = input(full_prompt).strip()
    if is_cancel(user_input):
        return None
    return user_input
```

**Usage**:
```python
title = get_input_with_cancel("Enter task title")
if title is None:
    ui.display_warning("Operation cancelled")
    return
```

**Validation Utilities**:
```python
def get_task_id_input() -> Optional[int]:
    """Get task ID from user with validation.

    Returns:
        Valid task ID integer, or None if cancelled or invalid
    """
    id_str = get_input_with_cancel("Enter task ID")
    if id_str is None:
        return None

    try:
        task_id = int(id_str)
        if task_id <= 0:
            ui.display_error("Task ID must be a positive number")
            return None
        return task_id
    except ValueError:
        ui.display_error("Please enter a valid numeric task ID")
        return None
```

---

## Testing Approach for Phase I

### Decision: Manual testing based on spec acceptance criteria

**Rationale**:
- Constitution allows manual testing for hackathon (§253-263)
- Faster iteration for Phase I
- Focus on demonstrating features, not test infrastructure
- Automated testing deferred to Phase II+

### Test Checklist Template

Create `tests/README.md` documenting test scenarios:

```markdown
# Test Scenarios for Polished CLI Todo

## Functional Tests

### Add Task
- [ ] Create task with title and description
- [ ] Create task with title only (empty description)
- [ ] Reject task with empty title
- [ ] Cancel during title input
- [ ] Cancel during description input
- [ ] Verify auto-generated ID increments

### View Tasks
- [ ] View empty task list (helpful message)
- [ ] View single task
- [ ] View multiple tasks (verify table formatting)
- [ ] Verify status icons (✅ vs ⭕)
- [ ] Verify color coding (green vs yellow)

### Mark Complete
- [ ] Mark pending task as complete (⭕→✅)
- [ ] Mark completed task as pending (✅→⭕)
- [ ] Invalid task ID error
- [ ] Cancel operation

### Update Task
- [ ] Update title
- [ ] Update description
- [ ] Update both
- [ ] Reject empty title
- [ ] Show before/after comparison
- [ ] Invalid task ID error
- [ ] Cancel operation

### Delete Task
- [ ] Delete with confirmation (y)
- [ ] Cancel deletion (n)
- [ ] Invalid task ID error

### Menu & Navigation
- [ ] All menu options work (1-6)
- [ ] Invalid menu option shows error
- [ ] Exit option (6) terminates cleanly

## Edge Cases

- [ ] Long title (500 chars) wraps/truncates correctly
- [ ] Special characters and emojis display correctly
- [ ] Non-numeric task ID input handled gracefully
- [ ] ID never reused after deletion
- [ ] >50 tasks display with best-effort formatting

## Cross-Platform

- [ ] Windows Terminal - all features work
- [ ] macOS Terminal.app - all features work
- [ ] iTerm2 - all features work

## Performance

- [ ] Startup time <2 seconds
- [ ] Full workflow <60 seconds

## Code Quality

- [ ] ruff check passes (zero violations)
- [ ] mypy type check passes
- [ ] All functions have docstrings
- [ ] All functions have type hints
```

---

## Summary of Research Findings

### Technologies Selected

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Terminal UI | Rich 13.7+ | Best declarative API, cross-platform, emoji support |
| Data Model | Python dataclasses | Built-in, clean syntax, prepares for Phase II |
| Storage | Module-level list | Simplest for in-memory, function-based access |
| Error Handling | Return None/False | Explicit flow, simpler for demo than exceptions |
| Input Validation | Keyword cancellation | User-friendly, discoverable, matches spec |
| Testing | Manual checklist | Faster iteration, deferred automation to Phase II |
| Code Style | PEP 8 + type hints | Constitution requirement, enables better codegen |

### Best Practices Adopted

1. **Rich Patterns**:
   - Console singleton for consistent state
   - Table for structured data (task lists)
   - Panel for content sections (before/after)
   - Style markup for inline formatting

2. **PEP 8 Compliance**:
   - Type hints on all functions
   - Google-style docstrings
   - 79-character line limit
   - Import organization (stdlib, third-party, local)

3. **Separation of Concerns**:
   - models.py: Data definitions only
   - storage.py: Data management only
   - operations.py: Business logic only
   - ui.py: Display formatting only
   - main.py: User interaction only

4. **Progressive Complexity**:
   - No premature optimization (list instead of dict)
   - No unnecessary abstractions (functions instead of classes)
   - Clear migration path to Phase II (database, exception handling)

### Implementation Ready

All technical unknowns resolved. Ready to proceed to Phase 1 (data model and contracts generation).

**Next Step**: Generate `data-model.md` with detailed Task entity specification.
