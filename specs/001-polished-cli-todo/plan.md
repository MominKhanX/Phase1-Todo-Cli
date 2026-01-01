# Implementation Plan: Polished CLI Todo Application - Phase I

**Branch**: `001-polished-cli-todo` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-polished-cli-todo/spec.md`

## Summary

Build a beautiful command-line todo application with Rich terminal UI, in-memory storage, and 5 CRUD operations (Add, Delete, Update, View, Mark Complete). Application targets hackathon judges evaluating spec-driven development, clean code principles, and user experience. All code generated from specifications using Claude Code - zero manual coding.

**Primary Requirement**: Console application with visually stunning Rich-based UI, comprehensive input validation, and polished user experience for demonstration purposes.

**Technical Approach**: Layered architecture with clear separation of concerns - Domain Model (Task dataclass) → Data Layer (in-memory list management) → Business Logic (CRUD operations with validation) → Presentation Layer (Rich terminal formatting). Flow: User input → UI validates → Operations execute → Storage persists → UI displays result with visual feedback.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Rich library (terminal UI), Python standard library (datetime, dataclasses)
**Storage**: In-memory Python list (no persistence, data lost on exit)
**Testing**: Manual validation against acceptance criteria from spec
**Target Platform**: Cross-platform CLI (Windows Terminal, iTerm2, Terminal.app)
**Project Type**: Single Python console application
**Performance Goals**: <2s startup, <60s complete workflow (add→view→mark→update→delete), instant response (<100ms) for all CRUD operations
**Constraints**: In-memory only (no files/database), Rich library exclusive for UI, zero crashes on invalid input, PEP 8 compliance with type hints
**Scale/Scope**: Up to 50 tasks with guaranteed formatting, unlimited tasks with best-effort display

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ Principle 1: Spec-Driven Development
- **Status**: PASS
- **Evidence**: All code generated via `/sp.implement` from spec.md
- **Compliance**: Specification complete with user stories, requirements, success criteria

### ✅ Principle 2: Progressive Complexity
- **Status**: PASS
- **Evidence**: Phase I console app before web/AI phases
- **Compliance**: Simplest viable implementation - in-memory storage, basic CLI

### ✅ Principle 3: User-Centric Design
- **Status**: PASS
- **Evidence**:
  - 5 user stories prioritized by value (P1, P2, P3)
  - Helpful error messages (red color, clear instructions)
  - Cancellation support ("cancel"/"back" keywords)
  - Visual feedback (✅/⭕ icons, green/yellow/red colors)
- **Compliance**: FR-004, FR-004a, SC-004 address user experience

### ✅ Principle 4: Clean Architecture
- **Status**: PASS
- **Evidence**: Layered architecture with separation of concerns
  - Domain Model: models.py (Task dataclass)
  - Data Layer: storage.py (in-memory list management)
  - Business Logic: operations.py (CRUD with validation)
  - Presentation: ui.py (Rich formatting), main.py (entry point)
- **Compliance**: FR-018 specifies modular structure

### ✅ Principle 5: AI-First Development
- **Status**: PASS
- **Evidence**: Claude Code generates all implementation from specs
- **Compliance**: Constitution §1 requirement, hackathon criterion

### ✅ Principle 6: Security by Default
- **Status**: N/A (Phase I - single user, no auth)
- **Evidence**: Input validation enforced (FR-004, FR-007)
- **Compliance**: Phase I exemption, validation present

### ✅ Principle 7: Observability and Debugging
- **Status**: PASS
- **Evidence**:
  - Comprehensive error handling with helpful messages (SC-004)
  - Color-coded feedback (red errors, yellow warnings, green success)
  - No crashes requirement (SC-002, FR-019)
- **Compliance**: FR-009, FR-019, SC-002

### Code Quality Standards Check

**✅ PEP 8 Compliance**
- FR-017: Type hints and docstrings required
- SC-008: Zero PEP 8 violations

**✅ Meaningful Names**
- Module names: models, storage, operations, ui, main
- Functions: add_task(), delete_task(), update_task(), view_tasks(), mark_complete()

**✅ Single Responsibility**
- models.py: Task definition only
- storage.py: Data management only
- operations.py: Business logic only
- ui.py: Display formatting only
- main.py: User input and menu loop only

**✅ Error Handling**
- FR-004: Validation on all inputs
- Edge cases documented in spec
- Cancellation support (FR-004a)

**Post-Phase 1 Re-check**: ✅ All gates PASS

## Project Structure

### Documentation (this feature)

```text
specs/001-polished-cli-todo/
├── spec.md              # Feature specification
├── plan.md              # This file (/sp.plan output)
├── research.md          # Phase 0 output - Rich library patterns, PEP 8 guidelines
├── data-model.md        # Phase 1 output - Task entity definition
├── quickstart.md        # Phase 1 output - Running the application
├── checklists/
│   └── requirements.md  # Spec quality validation
└── contracts/           # N/A for Phase I (no API endpoints)
```

### Source Code (repository root)

```text
src/
├── models.py            # Task dataclass with type hints
├── storage.py           # In-memory list management, ID generation
├── operations.py        # CRUD operations with validation
├── ui.py                # Rich terminal formatting (tables, panels, colors)
└── main.py              # Entry point, menu loop, user input handling

tests/                   # Manual testing based on acceptance criteria
└── README.md            # Test scenarios documentation

pyproject.toml           # UV dependency management
README.md                # Setup and running instructions
CLAUDE.md                # Claude Code instructions (from template)
.specify/                # Spec-Kit Plus configuration
```

**Structure Decision**: Single project structure selected (Option 1 from template). This is a standalone console application with no web frontend/backend split, no API layer, and no mobile components. All code resides in `src/` directory with clear module separation following layered architecture pattern.

## Complexity Tracking

> No constitution violations requiring justification.

## Architecture

### Design Decisions

**1. ID Generation Strategy**

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| **A. Simple counter** | Global `_next_id` variable in storage.py, increment on each add | Simple, predictable, no dependencies | Requires manual tracking, resets on restart |
| B. UUID | `uuid.uuid4()` for unique IDs | Universally unique, no tracking needed | Overkill for in-memory app, harder to reference by user ("task uuid-abc-123") |
| C. Timestamp-based | Unix timestamp as ID | Auto-generated, sortable | Not human-friendly, collision risk with fast operations |

**Decision**: **Option A - Simple counter variable**

**Rationale**:
- Aligns with spec clarification (Q1): IDs never reused, continuous incrementing
- Human-friendly for CLI users ("task 1", "task 5")
- Sufficient for in-memory scope (<50 tasks)
- Simple implementation matches progressive complexity principle
- Easy to demo and test

**Tradeoff Accepted**: Counter resets on restart (acceptable - Phase I loses all data on exit anyway per spec)

**Implementation**: `storage.py` maintains `_next_id` counter starting at 1, `get_next_id()` returns and increments

---

**2. Storage Structure**

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| **A. List of Task objects** | `tasks: List[Task] = []` | Natural Python idioms, simple iteration, order preservation | O(n) lookup by ID |
| B. Dictionary with ID keys | `tasks: Dict[int, Task] = {}` | O(1) lookup by ID | Premature optimization for <50 tasks, loses insertion order (pre-3.7) |
| C. Both (list + dict index) | Maintain both for fast lookup | Best of both worlds | Complexity overhead, sync issues |

**Decision**: **Option A - List of Task objects**

**Rationale**:
- Sufficient performance for guaranteed 50-task scope (SC-005)
- Simple to implement (`append`, list comprehension for filtering)
- Natural iteration order (creation order) for display
- Follows YAGNI principle (constitution §152)
- Easy to demonstrate and reason about

**Tradeoff Accepted**: O(n) search for find_task_by_id() - negligible impact at <50 tasks (50 iterations < 1ms)

**Implementation**: `storage.py` exports `_tasks: List[Task]` with functions: `get_all_tasks()`, `add_task_to_storage()`, `find_task_by_id()`, `remove_task()`

---

**3. Rich Library Integration**

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| **A. Centralized ui.py** | All Rich imports and formatting in ui.py module | Clean separation, testable, single import point | Requires passing data to ui functions |
| B. Scattered Rich calls | Import Rich in each module as needed | Convenient, less data passing | Hard to maintain, violates separation of concerns |
| C. UI class | OOP wrapper around Rich Console | Encapsulation | Unnecessary abstraction for simple app |

**Decision**: **Option A - Centralized ui.py module**

**Rationale**:
- Aligns with clean architecture principle (§94-106)
- FR-020: Rich library exclusive for formatting
- Single point of change if UI requirements evolve
- Enables independent testing of business logic (operations.py without Rich dependency)
- Follows FR-018 modular organization

**Tradeoff Accepted**: Extra function calls to pass task data to ui.py - negligible performance cost, significant architectural benefit

**Implementation**: ui.py exports:
- `display_welcome()` - ASCII art banner
- `display_menu()` - Menu with emojis and colors
- `display_tasks(tasks)` - Rich Table with formatting
- `display_success(message)`, `display_error(message)`, `display_warning(message)`
- `display_before_after(old, new)` - Panel comparison

---

**4. Error Handling Approach**

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| **A. Return None/False** | Functions return None on error, caller checks | Explicit flow, simple to demo | Less Pythonic, requires manual checks |
| B. Raise exceptions | Custom exceptions for validation errors | Pythonic, centralized handling | Complex for demo, harder to follow |
| C. Result objects | Return (success, data, error) tuple | Explicit all states | Verbose, overkill for simple app |

**Decision**: **Option A - Return None/False on errors, check in main.py**

**Rationale**:
- Explicit control flow easier to demonstrate and debug
- main.py checks return values, calls ui.display_error() with message
- Simpler for hackathon demo (judges can follow logic easily)
- Matches user input validation pattern (check if empty, retry)
- Aligns with progressive complexity (save exceptions for Phase II+)

**Tradeoff Accepted**: Less idiomatic Python - acceptable for Phase I simplicity, will refactor in Phase II with exception middleware

**Implementation**:
- operations.py functions return `Task | None` or `bool`
- main.py: `if result is None: ui.display_error(...)`
- operations.py includes error reason in docstrings

---

**5. Cancellation Mechanism**

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| **A. Keyword detection** | Check input for "cancel"/"back" | Discoverable, explicit | Requires all input prompts to check |
| B. Ctrl+C intercept | Signal handler returns to menu | Standard CLI pattern | Can feel destructive to users |
| C. Empty input | Treat blank input as cancel | Implicit | Ambiguous (empty valid for description) |

**Decision**: **Option A - Keywords "cancel" or "back"**

**Rationale**:
- Matches spec clarification (Q3): "Allow typing 'cancel' or 'back'"
- FR-004a requirement
- Beginner-friendly for hackathon demo
- Prompts can hint: "(or type 'cancel' to abort)"
- Clear user intent

**Implementation**:
- `main.py` defines `is_cancel(input: str) -> bool` utility
- All input prompts: `if is_cancel(user_input): return to menu`

## Development Approach

### Foundation-First Iterative Build

**Phase 0: Foundation** (Models + Storage)
1. Create `src/models.py`
   - Task dataclass with fields: id, title, description, completed, created_at
   - Type hints: `id: int`, `title: str`, `description: str`, `completed: bool`, `created_at: datetime`
   - Default values: `completed=False`, `created_at=field(default_factory=datetime.now)`

2. Create `src/storage.py`
   - Module-level variables: `_tasks: List[Task] = []`, `_next_id: int = 1`
   - Functions: `get_next_id()`, `get_all_tasks()`, `add_task_to_storage(task)`, `find_task_by_id(id)`, `remove_task(id)`
   - All functions with type hints and docstrings

**Phase 1: Core Operations** (Business Logic)
3. Create `src/operations.py`
   - `add_task(title, description) -> Task | None` - validate title non-empty, create Task, add to storage
   - `view_tasks() -> List[Task]` - return all tasks from storage
   - `update_task(task_id, title, description) -> Task | None` - find task, validate, update fields
   - `delete_task(task_id) -> bool` - find task, remove from storage
   - `mark_complete(task_id) -> Task | None` - find task, toggle completed status

**Phase 2: UI Layer** (Presentation)
4. Create `src/ui.py`
   - Rich Console singleton
   - Display functions (welcome, menu, tasks table, messages, panels)
   - Color scheme: green success, red error, yellow warning, yellow pending, green completed
   - Table with columns: ID, Status Icon, Title, Description, Created
   - ASCII art banner

**Phase 3: Integration** (Glue Code)
5. Create `src/main.py`
   - Menu loop: display menu, get choice (1-6)
   - Input handlers for each operation
   - Cancellation check (`is_cancel()`)
   - Error display on invalid inputs
   - Exit handler with goodbye message

**Phase 4: Polish** (Refinements)
6. Error handling refinements
   - Test all edge cases from spec
   - Add helpful hints to prompts
   - Confirm before delete
   - Before/after comparison for update

7. Visual refinements
   - ASCII art title
   - Panel borders and spacing
   - Icon/emoji placement
   - Color consistency

### Dependency Order

Implement modules in this order (bottom-up):
1. `models.py` (no dependencies)
2. `storage.py` (depends on models)
3. `operations.py` (depends on models, storage)
4. `ui.py` (depends on models for display, no business logic)
5. `main.py` (depends on operations, ui)

### Code Generation Workflow

1. Run `/sp.tasks` to break plan into implementable tasks
2. For each task:
   - Review task specification and acceptance criteria
   - Run `/sp.implement <task-name>` to generate code
   - If generated code incorrect, refine task spec (never manual edit)
3. Manual testing against acceptance criteria
4. Commit with meaningful message: `feat: implement task viewing with Rich table`

## Testing Strategy

### Manual Validation Approach

Test against specification acceptance criteria and success criteria after each module complete.

**Acceptance Criteria Testing**:

User Story 1 (View Tasks):
- [ ] Empty state: Launch app, view tasks, verify helpful guidance message
- [ ] Multiple tasks: Add 3 tasks (2 pending, 1 complete), view tasks, verify table formatting
- [ ] Status colors: Verify ✅ green for completed, ⭕ yellow for pending
- [ ] Readability: Check spacing, borders, column alignment

User Story 2 (Add Task):
- [ ] Guided input: Select Add, verify prompts show title and description fields with cancel hint
- [ ] Create task: Add "Complete project report" / "Finish sections 3-5", verify auto-generated ID, completed=false, timestamp
- [ ] Success message: Verify green celebration message after create
- [ ] Empty title: Try empty title, verify red error and re-prompt
- [ ] Cancellation: Type "cancel" at title prompt, verify return to menu

User Story 3 (Mark Complete):
- [ ] Prompting: Select Mark Complete, verify task list displayed for reference
- [ ] Toggle to complete: Mark pending task, verify ⭕→✅ change and success message
- [ ] Toggle to pending: Mark completed task again, verify ✅→⭕ change
- [ ] Invalid ID: Enter non-existent ID, verify red error with valid ID list

User Story 4 (Update Task):
- [ ] Display current: Select Update with valid ID, verify current details shown
- [ ] Update fields: Provide new title/description, verify before/after comparison panels
- [ ] Success: Confirm update, verify green message and task appears updated in next view
- [ ] Empty title: Try empty title, verify yellow warning and keeps original
- [ ] Invalid ID: Enter invalid ID, verify red error with valid range

User Story 5 (Delete Task):
- [ ] Show task: Select Delete with valid ID, verify task shown with formatting
- [ ] Confirm delete: Enter 'y', verify success animation and task removed
- [ ] Cancel delete: Enter 'n', verify operation cancelled and task remains
- [ ] Invalid ID: Enter invalid ID, verify red error with valid IDs

**Edge Case Testing**:

- [ ] Invalid menu: Enter "7" or "abc", verify red error and menu re-display
- [ ] Long title: Enter 500 char title, verify wrapping/truncation in table
- [ ] Non-numeric ID: Enter "abc" for task ID, verify red error and numeric prompt
- [ ] Special chars: Add task with emojis and unicode, verify correct storage and display
- [ ] Exit: Select Exit, verify goodbye message and clean termination
- [ ] Empty description: Add task with empty description, verify accepted
- [ ] ID reuse: Add 5 tasks, delete #3, add new task, verify new task is #6 not #3
- [ ] Over 50 tasks: Add 51+ tasks, verify display still functional (best-effort)

**Success Criteria Validation**:

- [ ] SC-001: Time full workflow (add→view→mark→view updated), target <60s
- [ ] SC-002: Verify all 5 CRUD ops execute without crashes on valid inputs
- [ ] SC-003: Subjective - UI visually appealing with clear formatting
- [ ] SC-004: Test all invalid inputs, verify 100% have helpful error messages
- [ ] SC-005: Add 50 tasks, verify clear formatting; add 51+, verify best-effort display
- [ ] SC-006: View mixed tasks, verify <2s to distinguish completed vs pending by color
- [ ] SC-007: Launch app, verify welcome banner displays in <2s
- [ ] SC-008: Run `ruff check src/` or `flake8 src/`, verify zero violations
- [ ] SC-009: Review imports, verify no circular dependencies, clear separation
- [ ] SC-010: Test on Windows Terminal, iTerm2 (Mac), Terminal.app - verify no crashes

### Cross-Platform Testing

Test on three target platforms before submission:
1. **Windows Terminal** - Windows 11
2. **iTerm2** - macOS
3. **Terminal.app** - macOS

Verify:
- Rich rendering works correctly
- Colors display properly
- Emojis render (✅ ⭕ ✏️ 🗑️ 📋)
- No encoding issues
- Table borders align correctly

### Demo Video Preparation

Record <90 second demo showing:
1. Welcome banner (2s)
2. Add task: "Prepare hackathon demo" (5s)
3. View tasks: Show table (3s)
4. Add second task: "Submit Phase I" (5s)
5. Mark first task complete: Show toggle (5s)
6. View tasks: Show status change (3s)
7. Update task: Change description with before/after (8s)
8. Delete task: Show confirmation (5s)
9. View final task list (3s)
10. Error demo: Invalid menu choice, invalid task ID (5s)
11. Cancel demo: Start add, type "cancel" (5s)
12. Exit gracefully (2s)

Total: ~55 seconds, leaving buffer for narration.

## Technical Specifications

### Module Interfaces

**models.py**
```python
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

**storage.py**
```python
from typing import List, Optional
from models import Task

def get_next_id() -> int: ...
def get_all_tasks() -> List[Task]: ...
def add_task_to_storage(task: Task) -> None: ...
def find_task_by_id(task_id: int) -> Optional[Task]: ...
def remove_task(task_id: int) -> bool: ...
```

**operations.py**
```python
from typing import List, Optional
from models import Task

def add_task(title: str, description: str) -> Optional[Task]: ...
def view_tasks() -> List[Task]: ...
def update_task(task_id: int, title: str, description: str) -> Optional[Task]: ...
def delete_task(task_id: int) -> bool: ...
def mark_complete(task_id: int) -> Optional[Task]: ...
```

**ui.py**
```python
from typing import List
from models import Task
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console: Console

def display_welcome() -> None: ...
def display_menu() -> None: ...
def display_tasks(tasks: List[Task]) -> None: ...
def display_success(message: str) -> None: ...
def display_error(message: str) -> None: ...
def display_warning(message: str) -> None: ...
def display_before_after(old_task: Task, new_task: Task) -> None: ...
```

**main.py**
```python
def is_cancel(user_input: str) -> bool: ...
def handle_add_task() -> None: ...
def handle_view_tasks() -> None: ...
def handle_update_task() -> None: ...
def handle_delete_task() -> None: ...
def handle_mark_complete() -> None: ...
def main_menu_loop() -> None: ...
def main() -> None: ...

if __name__ == "__main__":
    main()
```

### Rich Library Patterns

**Console Singleton**:
```python
# ui.py
from rich.console import Console
console = Console()
```

**Table for Task List**:
```python
table = Table(title="📋 Your Tasks", show_header=True, header_style="bold magenta")
table.add_column("ID", style="cyan", width=6)
table.add_column("Status", width=8)
table.add_column("Title", style="white", width=30)
table.add_column("Description", style="dim", width=40)
table.add_column("Created", style="dim", width=20)

for task in tasks:
    status_icon = "[green]✅[/green]" if task.completed else "[yellow]⭕[/yellow]"
    title_style = "[green]" if task.completed else "[yellow]"
    # ... add_row
```

**Panel for Sections**:
```python
panel = Panel(
    content,
    title="🎯 Title",
    border_style="green",
    padding=(1, 2)
)
console.print(panel)
```

**Style Strings for Colors**:
```python
console.print("[green]✅ Success message[/green]")
console.print("[red]❌ Error message[/red]")
console.print("[yellow]⚠️  Warning message[/yellow]")
```

### PEP 8 Guidelines

**Type Hints**: All function signatures, return types, variables
```python
def add_task(title: str, description: str) -> Optional[Task]:
    tasks: List[Task] = get_all_tasks()
    ...
```

**Docstrings**: Module, class, and function level
```python
def add_task(title: str, description: str) -> Optional[Task]:
    """Create a new task with the given title and description.

    Args:
        title: Task title, must be non-empty
        description: Task description, can be empty

    Returns:
        Created Task object if successful, None if validation fails
    """
```

**Line Length**: Max 79 characters
**Indentation**: 4 spaces (no tabs)
**Imports**: Standard library, third-party, local (grouped with blank lines)
**Naming**: `snake_case` for functions/variables, `PascalCase` for classes

### Environment Setup

**pyproject.toml** (UV format):
```toml
[project]
name = "polished-cli-todo"
version = "0.1.0"
description = "Beautiful CLI todo app with Rich UI"
requires-python = ">=3.13"
dependencies = [
    "rich>=13.7.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**Installation & Running**:
```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create venv and install dependencies
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e .

# Run application
python src/main.py
```

## Deliverables Checklist

### Code Files
- [ ] `src/models.py` - Task dataclass with type hints
- [ ] `src/storage.py` - In-memory list management
- [ ] `src/operations.py` - CRUD operations with validation
- [ ] `src/ui.py` - Rich terminal formatting
- [ ] `src/main.py` - Entry point and menu loop

### Documentation
- [ ] `README.md` - Setup and running instructions
- [ ] `CLAUDE.md` - Claude Code guidance for this project
- [ ] `specs/001-polished-cli-todo/spec.md` - Feature specification (exists)
- [ ] `specs/001-polished-cli-todo/plan.md` - This file (exists)
- [ ] `specs/001-polished-cli-todo/research.md` - Phase 0 research
- [ ] `specs/001-polished-cli-todo/data-model.md` - Phase 1 data model
- [ ] `specs/001-polished-cli-todo/quickstart.md` - Phase 1 quick start

### Configuration
- [ ] `pyproject.toml` - UV dependency management
- [ ] `.gitignore` - Python, venv, IDE files
- [ ] `.specify/` - Spec-Kit Plus configuration (exists)

### Testing
- [ ] All acceptance criteria validated
- [ ] All edge cases tested
- [ ] All success criteria met
- [ ] Cross-platform testing complete (Windows, macOS)
- [ ] PEP 8 linting passes

### Submission
- [ ] Demo video recorded (<90 seconds)
- [ ] GitHub repository public
- [ ] README with clear instructions
- [ ] All code committed and pushed

## Next Steps

1. **Phase 0: Research** - Generate `research.md`
   - Rich library documentation review
   - PEP 8 style guide summary
   - Best practices for console applications

2. **Phase 1: Design** - Generate `data-model.md` and `quickstart.md`
   - Task entity detailed specification
   - Storage layer design
   - Quick start guide for running app

3. **Phase 2: Tasks** - Run `/sp.tasks` (separate command, not part of /sp.plan)
   - Break down plan into implementable tasks
   - Define acceptance tests per task
   - Create dependency-ordered task list

4. **Phase 3: Implementation** - Run `/sp.implement` per task
   - Generate code from specifications
   - Manual testing per task
   - Iterate on specs if needed

5. **Phase 4: Submission**
   - Record demo video
   - Prepare submission form
   - Submit before Dec 7, 2025 deadline
