# Implementation Tasks: Polished CLI Todo Application - Phase I

**Feature**: 001-polished-cli-todo
**Branch**: `001-polished-cli-todo`
**Created**: 2026-01-01
**Spec**: [spec.md](./spec.md) | **Plan**: [plan.md](./plan.md)

## Overview

This task breakdown follows the foundation-first approach from plan.md, organizing work into discrete, testable units. Each task is designed to take 15-30 minutes to implement and verify.

**Total Tasks**: 19
**Organization**: 5 phases (Foundation → Core Operations → UI Layer → Integration → Polish)
**Approach**: Bottom-up dependency order (models → storage → operations → ui → main)

## Task Status Legend

- `- [ ]` Not started
- `- [x]` Completed
- `[P]` Parallelizable (can run concurrently with other [P] tasks)
- `[US#]` User Story reference (e.g., [US1] = User Story 1)

---

## Phase 1: Setup & Foundation

**Goal**: Initialize project structure and create foundation layers (domain model + data storage)

**Dependencies**: None - start here

**Tasks**:

- [x] T001 Create project directory structure (src/, tests/, specs/, .specify/)
- [x] T002 [P] Initialize pyproject.toml with UV configuration and Rich dependency
- [x] T003 [P] Create .gitignore for Python, venv, and IDE files
- [x] T004 [US1] Implement Task dataclass in src/models.py
- [x] T005 [US1] Implement in-memory storage layer in src/storage.py

**Acceptance Criteria**:
- Project structure matches plan.md specification
- Can import Task and create instances
- Can add tasks to storage and retrieve them
- UV environment installs Rich library successfully

---

## Phase 2: Core Operations (Business Logic)

**Goal**: Implement all CRUD operations for task management

**Dependencies**: Phase 1 (models.py, storage.py must exist)

**User Stories Covered**:
- US1 (View Tasks - P1)
- US2 (Add Tasks - P1)
- US3 (Mark Complete - P2)
- US4 (Update Tasks - P3)
- US5 (Delete Tasks - P3)

### User Story 1: View All Tasks with Visual Clarity (P1)

**Story Goal**: Users can see all their tasks in a formatted list

**Independent Test**: Add 3 tasks via Python REPL, call view_tasks(), verify 3 tasks returned

**Tasks**:

- [x] T006 [US1] Implement view_tasks() function in src/operations.py

**Test Scenarios**:
```python
# Empty list
tasks = view_tasks()
assert len(tasks) == 0

# With tasks
add_task("Task 1", "Description 1")
add_task("Task 2", "Description 2")
tasks = view_tasks()
assert len(tasks) == 2
assert tasks[0].title == "Task 1"
```

---

### User Story 2: Add New Tasks with Guided Input (P1)

**Story Goal**: Users can create new tasks with title and description

**Independent Test**: Call add_task() with valid/invalid inputs, verify task created or None returned

**Tasks**:

- [x] T007 [US2] Implement add_task(title, description) function in src/operations.py

**Test Scenarios**:
```python
# Valid task
task = add_task("Buy groceries", "Milk and eggs")
assert task is not None
assert task.id == 1
assert task.completed == False

# Empty title
task = add_task("", "Description")
assert task is None

# Valid title, empty description
task = add_task("Valid title", "")
assert task is not None
```

---

### User Story 3: Mark Tasks as Complete (P2)

**Story Goal**: Users can toggle task completion status

**Independent Test**: Create task, mark complete, verify status changes; try invalid ID

**Tasks**:

- [x] T008 [US3] Implement mark_complete(task_id) function in src/operations.py

**Test Scenarios**:
```python
# Mark pending task complete
task = add_task("Task", "Desc")
result = mark_complete(task.id)
assert result is True
updated_task = find_task_by_id(task.id)
assert updated_task.completed == True

# Mark completed task pending (toggle)
result = mark_complete(task.id)
assert result is True
updated_task = find_task_by_id(task.id)
assert updated_task.completed == False

# Invalid ID
result = mark_complete(999)
assert result is False
```

---

### User Story 4: Update Task Details for Accuracy (P3)

**Story Goal**: Users can edit task title and/or description

**Independent Test**: Create task, update fields, verify changes; try invalid ID and empty title

**Tasks**:

- [x] T009 [US4] Implement update_task(task_id, title, description) function in src/operations.py

**Test Scenarios**:
```python
# Update title only
task = add_task("Old Title", "Description")
result = update_task(task.id, "New Title", None)
assert result is True
updated = find_task_by_id(task.id)
assert updated.title == "New Title"
assert updated.description == "Description"  # Unchanged

# Update description only
result = update_task(task.id, None, "New Desc")
assert result is True
updated = find_task_by_id(task.id)
assert updated.description == "New Desc"

# Update both
result = update_task(task.id, "Both", "Changed")
assert result is True

# Empty title (should fail)
result = update_task(task.id, "", "Desc")
assert result is False

# Invalid ID
result = update_task(999, "Title", "Desc")
assert result is False
```

---

### User Story 5: Delete Tasks with Confirmation Safety (P3)

**Story Goal**: Users can remove tasks permanently with confirmation

**Independent Test**: Create task, delete it, verify removed; add new task, verify ID incremented

**Tasks**:

- [x] T010 [US5] Implement delete_task(task_id) function in src/operations.py

**Test Scenarios**:
```python
# Delete existing task
task = add_task("Task", "Desc")
task_id = task.id
result = delete_task(task_id)
assert result is True
assert find_task_by_id(task_id) is None

# ID not reused
new_task = add_task("New", "Task")
assert new_task.id > task_id

# Invalid ID
result = delete_task(999)
assert result is False
```

---

## Phase 3: UI Layer (Presentation)

**Goal**: Create Rich terminal UI components for display and input

**Dependencies**: Phase 1 (models.py for type hints), Phase 2 (operations.py for testing)

**User Stories Covered**: All (UI serves all user stories)

**Tasks**:

- [x] T011 [P] Implement display functions in src/ui.py (welcome_banner, menu, success, error, info)
- [x] T012 [P] Implement display_task_table(tasks) function in src/ui.py
- [x] T013 [P] Implement input prompt functions in src/ui.py (prompt_for_title, prompt_for_description, prompt_for_task_id, confirm_action)

**Acceptance Criteria**:
- Welcome banner displays with ASCII art
- Menu shows 6 options with emojis
- Task table uses Rich Table with proper columns
- Success messages in green, errors in red
- All prompts handle "cancel"/"back" keywords
- Input prompts return None on cancel

**Test Scenarios**:
```python
# Test display functions (visual verification)
from ui import display_welcome_banner, display_menu
display_welcome_banner()  # See ASCII art
display_menu()  # See colored menu

# Test task table
from models import Task
from datetime import datetime
tasks = [
    Task(1, "Task 1", "Desc 1", False, datetime.now()),
    Task(2, "Task 2", "Desc 2", True, datetime.now())
]
display_task_table(tasks)  # See formatted table with colors

# Test prompts (manual test)
title = prompt_for_title()  # Type "cancel", verify None returned
title = prompt_for_title()  # Type "Test", verify "Test" returned
```

---

## Phase 4: Integration (Main Application)

**Goal**: Wire UI, operations, and main menu loop together into complete workflows

**Dependencies**: Phase 2 (operations.py), Phase 3 (ui.py)

**User Stories Covered**: All 5 user stories

**Tasks**:

- [x] T014 Create main menu loop in src/main.py
- [x] T015 [US2] Integrate add task workflow (menu option 1)
- [x] T016 [US1] Integrate view tasks workflow (menu option 2)
- [x] T017 [US4] Integrate update task workflow (menu option 3)
- [x] T018 [US3] Integrate mark complete workflow (menu option 4)
- [x] T019 [US5] Integrate delete task workflow (menu option 5)

**Acceptance Criteria**:
- Menu loop displays and accepts input 1-6
- Each menu option calls correct workflow
- All workflows handle valid input, errors, and cancellation
- Application returns to menu after each operation
- Exit option (6) terminates cleanly with goodbye message

**Test Scenarios** (Manual):

**T014 - Main Menu Loop**:
```bash
python src/main.py
# See welcome banner
# See menu with 6 options
# Enter 1, see "Add Task" prompt
# Enter 6, see goodbye message, app exits
```

**T015 - Add Task Workflow**:
```bash
# Happy path
Choose option: 1
Enter title: Buy groceries
Enter description: Milk and eggs
# See green success message "Task #1 created"
# Return to menu

# Empty title error
Choose option: 1
Enter title: [press Enter]
# See red error "Title cannot be empty"
# Return to menu

# Cancel at title
Choose option: 1
Enter title: cancel
# See "Operation cancelled"
# Return to menu

# Cancel at description
Choose option: 1
Enter title: Test
Enter description: back
# See "Operation cancelled"
# Return to menu
```

**T016 - View Tasks Workflow**:
```bash
# Empty state
Choose option: 2
# See message "No tasks yet. Add your first task!"

# With tasks (after adding 3 tasks)
Choose option: 2
# See table with 3 rows
# Verify ID, Status, Title, Description, Created columns
# Verify ⭕ for pending, ✅ for completed
```

**T017 - Update Task Workflow**:
```bash
# Happy path
Choose option: 4
Enter task ID: 1
# See current title and description
Enter new title: Updated Title
Enter new description: Updated Description
# See before/after comparison panels
# See green success message
# Return to menu

# Keep current values (press Enter)
Choose option: 4
Enter task ID: 1
Enter new title: [press Enter]
Enter new description: [press Enter]
# See "No changes made"
# Return to menu

# Invalid ID
Choose option: 4
Enter task ID: 999
# See red error "Task #999 not found"
# Return to menu

# Cancel
Choose option: 4
Enter task ID: cancel
# See "Operation cancelled"
# Return to menu
```

**T018 - Mark Complete Workflow**:
```bash
# Mark pending task complete
Choose option: 5
# See current task list for reference
Enter task ID: 1
# See green success "Task #1 marked as complete"
# Return to menu

# Verify in table
Choose option: 2
# See task #1 with ✅ and green color

# Toggle back to pending
Choose option: 5
Enter task ID: 1
# See "Task #1 marked as pending"

# Invalid ID
Choose option: 5
Enter task ID: 999
# See red error with valid IDs listed
```

**T019 - Delete Task Workflow**:
```bash
# Happy path with confirmation
Choose option: 6
Enter task ID: 1
# See task details to be deleted
Confirm deletion (y/n): y
# See green success "Task #1 deleted"
# Return to menu

# Cancel confirmation
Choose option: 6
Enter task ID: 2
Confirm deletion (y/n): n
# See "Deletion cancelled"
# Return to menu

# Invalid ID
Choose option: 6
Enter task ID: 999
# See red error "Task #999 not found"
```

---

## Phase 5: Polish & Cross-Cutting Concerns

**Goal**: Add final touches, error handling, and visual refinements

**Dependencies**: Phase 4 (all workflows must be integrated)

**Tasks**:

- [x] T020 Add comprehensive error handling for all edge cases
- [x] T021 Verify cancel/back support in all input prompts
- [x] T022 Add visual polish (ASCII art, status icons, color consistency)
- [x] T023 [P] Create README.md with setup instructions
- [x] T024 [P] Create test checklist document in tests/README.md

**Acceptance Criteria**:
- All invalid inputs show helpful, friendly error messages
- No crashes on any input
- Can type "cancel" or "back" at any prompt to abort
- Visual appearance matches spec requirements
- README has clear installation and running instructions

**Error Handling Test Scenarios**:

**T020 - Comprehensive Error Handling**:
```bash
# Invalid menu option
Enter choice: 7
# See red error "Please choose 1-6"

# Invalid menu option (non-numeric)
Enter choice: abc
# See red error "Please enter a number between 1-6"

# Non-numeric task ID
Enter task ID: abc
# See red error "Please enter a numeric task ID"

# Negative task ID
Enter task ID: -1
# See red error "Task ID must be positive"

# Zero task ID
Enter task ID: 0
# See red error "Task ID must be greater than 0"

# Very long title (500 chars)
Enter title: [500 character string]
# See warning "Title truncated to 200 characters" (if limit enforced)
# OR accept and display with wrapping

# Special characters and emojis
Enter title: Task with emoji 📋 and unicode 你好
Enter description: ✅ Special chars: @#$%^&*
# Store and display correctly
```

**T021 - Cancel/Back Support**:
```bash
# Test cancel in every workflow
# Add task - cancel at title: ✓
# Add task - cancel at description: ✓
# Update task - cancel at ID: ✓
# Update task - cancel at title: ✓
# Update task - cancel at description: ✓
# Mark complete - cancel at ID: ✓
# Delete task - cancel at ID: ✓
# Delete task - cancel at confirmation: ✓ (use 'n')
```

**T022 - Visual Polish**:
```bash
# Run full workflow, verify:
# - Welcome banner has ASCII art with borders
# - Menu has emojis: ✏️ 📋 ✅ 🔄 🗑️ ❌
# - Task table has proper borders and alignment
# - Status column shows ✅ (green) or ⭕ (yellow)
# - Completed tasks in green, pending in yellow
# - Success messages in green with ✅
# - Error messages in red with ❌
# - Warning messages in yellow with ⚠️
# - Panels for before/after comparison
# - Celebration message on task creation
```

**T023 - README.md**:
Contents should include:
- Project title and description
- Prerequisites (Python 3.13+, UV)
- Installation instructions (UV and pip methods)
- Running instructions (`python src/main.py`)
- Features list (5 CRUD operations)
- Screenshots/demo video link placeholder
- License (MIT)
- Credits (Rich library, Claude Code, Spec-Kit Plus)

**T024 - Test Checklist**:
Create `tests/README.md` with:
- All acceptance criteria from spec.md
- All edge cases from spec.md
- Cross-platform testing checklist
- Performance validation (startup <2s, workflow <60s)
- PEP 8 validation commands

---

## Dependencies & Execution Order

### Critical Path (Must Complete Sequentially)

```
Phase 1 (T001-T005: Setup + Foundation)
    ↓
Phase 2 (T006-T010: Core Operations - can parallelize some)
    ↓
Phase 3 (T011-T013: UI Layer - can parallelize all)
    ↓
Phase 4 (T014: Main loop, then T015-T019: Workflows)
    ↓
Phase 5 (T020-T024: Polish)
```

### Parallel Execution Opportunities

**Phase 1**:
- T002 (pyproject.toml) || T003 (.gitignore) [P]
  - Independent file operations
  - Can run simultaneously

**Phase 2 (Core Operations)**:
After T006 (view_tasks) completes:
- T007 (add_task) can start
- T008 (mark_complete), T009 (update_task), T010 (delete_task) depend on T007 completing
  - But T008, T009, T010 can run in parallel with each other after T007

**Phase 3 (UI Layer)**:
- T011, T012, T013 are ALL [P]
  - All work on src/ui.py but different functions
  - Can develop functions in parallel, merge at end
  - OR assign to different developers

**Phase 4 (Integration)**:
- T014 (main loop) MUST complete first
- After T014: T015, T016, T017, T018, T019 can run in parallel
  - Each works on different menu option
  - Each is independently testable

**Phase 5 (Polish)**:
- T023 (README.md) || T024 (test checklist) [P]
  - Independent documentation tasks

### Suggested Parallel Execution Plan

**Round 1** (3 parallel streams):
```
Stream A: T001 → T004 → T006 → T007 → T014 → T015
Stream B: T002 → T005 → T008 → T011 → T016
Stream C: T003 → T009 → T012 → T017
```

**Round 2** (merge + remaining):
```
All: T010 → T013 → T018 → T019 → T020 → T021 → T022
```

**Round 3** (final parallel):
```
Stream A: T023
Stream B: T024
```

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)

**Goal**: Demonstrate core functionality quickly

**Tasks for MVP** (Phases 1-2 only):
- T001-T007 (Setup + Foundation + Add + View)

**What You Get**:
- Can add tasks
- Can view tasks in table
- Basic Rich UI display
- No update/delete/mark complete yet

**Time Estimate**: ~2 hours

**Demo Capability**: "I can add tasks and see them in a beautiful table"

### Full Feature Scope

**All 19 Tasks** = Complete Phase I application

**Time Estimate**: ~6-8 hours

**Demo Capability**: All 5 CRUD operations with polished UI

### Incremental Delivery Plan

**Iteration 1** (MVP): T001-T007
- ✅ Can add tasks
- ✅ Can view tasks
- ❌ Cannot update/delete/mark complete

**Iteration 2** (Core Complete): +T008-T010
- ✅ All CRUD operations functional
- ❌ No integrated UI yet (Python REPL only)

**Iteration 3** (Basic UI): +T011-T014
- ✅ Menu-driven interface
- ❌ Workflows incomplete

**Iteration 4** (Full Integration): +T015-T019
- ✅ All workflows complete
- ❌ Rough edges remain

**Iteration 5** (Polish): +T020-T024
- ✅ Production-ready
- ✅ Error handling complete
- ✅ Documentation complete

---

## Validation Checklist

After completing all tasks, verify:

### Functional Completeness
- [ ] All 5 CRUD operations work correctly
- [ ] Menu navigation smooth and intuitive
- [ ] Can cancel any operation mid-flow
- [ ] Application never crashes on invalid input

### User Story Acceptance
- [ ] **US1 (View Tasks)**: Table displays with proper formatting, empty state handled
- [ ] **US2 (Add Tasks)**: Title/description prompts work, validation enforces non-empty title
- [ ] **US3 (Mark Complete)**: Status toggles correctly, visual feedback clear
- [ ] **US4 (Update Tasks)**: Before/after comparison shown, can keep current values
- [ ] **US5 (Delete Tasks)**: Confirmation required, task removed, ID not reused

### Success Criteria (from spec.md)
- [ ] **SC-001**: Full workflow (add→view→mark→update→delete→view) in <60 seconds
- [ ] **SC-002**: All 5 CRUD operations execute without crashes
- [ ] **SC-003**: UI visually appealing with Rich formatting
- [ ] **SC-004**: 100% of invalid inputs show helpful error messages
- [ ] **SC-005**: Task list displays clearly with 50+ tasks
- [ ] **SC-006**: Can distinguish completed vs pending in <2 seconds (color coding)
- [ ] **SC-007**: App starts and shows banner in <2 seconds
- [ ] **SC-008**: PEP 8 linting passes with zero violations
- [ ] **SC-009**: Modules have clear separation, no circular dependencies
- [ ] **SC-010**: Works on Windows Terminal, iTerm2, Terminal.app

### Code Quality
- [ ] All functions have type hints
- [ ] All functions have docstrings
- [ ] Line length ≤79 characters
- [ ] Imports organized (stdlib, third-party, local)
- [ ] No hardcoded values (except constants)
- [ ] PEP 8 compliant (`ruff check src/` passes)

### Documentation
- [ ] README.md complete with setup instructions
- [ ] Spec.md, plan.md, data-model.md in specs/ folder
- [ ] Test checklist in tests/README.md
- [ ] Code comments explain WHY, not WHAT

### Demo Readiness
- [ ] Can record <90 second demo video
- [ ] All features demonstrable
- [ ] Visual polish matches spec mockups
- [ ] No embarrassing errors during demo

---

## Notes

**Task Timing**: Each task designed for 15-30 minutes including:
- Implementation: 10-20 minutes
- Testing: 5-10 minutes

**Total Estimated Time**: 19 tasks × 20 minutes average = ~6-7 hours

**Blockers**:
- Phase 4 tasks (T014-T019) blocked until Phase 3 (UI) complete
- Phase 5 tasks (T020-T022) blocked until Phase 4 (Integration) complete
- Documentation (T023-T024) can start anytime, complete at end

**Spec-Driven Approach**:
- Each task references specific requirements from spec.md
- All code generated via Claude Code `/sp.implement` command
- Manual coding prohibited - refine specs if code incorrect

**Next Steps After Tasks Complete**:
1. Run manual testing checklist (tests/README.md)
2. Test on all 3 platforms (Windows, macOS, Linux)
3. Record demo video (<90 seconds)
4. Submit to hackathon (Dec 7, 2025)

---

**Last Updated**: 2026-01-01
**Ready for**: `/sp.implement` per task
