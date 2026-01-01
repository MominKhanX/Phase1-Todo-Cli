# Test Checklist - Polished CLI Todo (Phase I)

This document provides a comprehensive manual testing checklist for the Polished CLI Todo application. All tests should be performed before demo/release.

## Pre-Test Setup

- [ ] Python 3.13+ installed and verified (`python --version`)
- [ ] Dependencies installed (`uv sync` or `pip install rich>=13.7.0`)
- [ ] Application starts without errors (`python src/main.py`)
- [ ] Terminal supports colors (use Windows Terminal, iTerm2, or Terminal.app)

---

## Test Suite

### 1. Application Startup (T007, FR-011, FR-019, SC-007)

**Goal**: Verify application launches and displays welcome interface

- [ ] **TC-001**: Welcome banner displays with "✨ Polished CLI Todo - Phase I ✨" in cyan
- [ ] **TC-002**: Welcome banner has visible border/panel styling
- [ ] **TC-003**: Main menu displays with all 6 options numbered 1-6
- [ ] **TC-004**: Application starts in under 2 seconds (SC-007)
- [ ] **TC-005**: No errors or warnings during startup

**Expected Output**:
```
╭─────────────────────────────────────╮
│  ✨ Polished CLI Todo - Phase I ✨  │
╰─────────────────────────────────────╯

Main Menu:
  [1] View all tasks
  [2] Add new task
  [3] Mark task complete
  [4] Update task
  [5] Delete task
  [6] Exit

Choice:
```

---

### 2. View Tasks - Empty State (US1, FR-002, T016)

**Goal**: Verify viewing tasks when none exist

- [ ] **TC-006**: Select option `1` from main menu
- [ ] **TC-007**: See info message "No tasks yet. Add your first task!" in blue
- [ ] **TC-008**: Message includes ℹ icon
- [ ] **TC-009**: Returns to main menu after viewing
- [ ] **TC-010**: No errors or crashes

---

### 3. Add Task - Happy Path (US2, FR-003, T015)

**Goal**: Verify successful task creation

- [ ] **TC-011**: Select option `2` from main menu
- [ ] **TC-012**: See "➕ Add New Task" header in bold
- [ ] **TC-013**: Prompt displays "Task title:" in cyan
- [ ] **TC-014**: Enter title: "Buy groceries"
- [ ] **TC-015**: Prompt displays "Description (optional):" in cyan
- [ ] **TC-016**: Enter description: "Milk, eggs, bread"
- [ ] **TC-017**: See success message "✓ Task added successfully! (ID: 1)" in green
- [ ] **TC-018**: Message includes ✓ icon
- [ ] **TC-019**: Returns to main menu
- [ ] **TC-020**: No errors during operation

---

### 4. Add Task - Edge Cases (FR-004, SC-004)

**Goal**: Verify validation and error handling for add task

- [ ] **TC-021**: Add task with empty title (just press Enter)
  - Expected: Red error "✗ Task title cannot be empty."
- [ ] **TC-022**: Add task with whitespace-only title ("   ")
  - Expected: Red error "✗ Task title cannot be empty."
- [ ] **TC-023**: Add task with title but empty description
  - Expected: Success, task created with empty description
- [ ] **TC-024**: Add task with very long title (200+ characters)
  - Expected: Success, full title stored and displayed
- [ ] **TC-025**: Add task with special characters in title ("Task #1 @home!")
  - Expected: Success, special characters preserved

---

### 5. View Tasks - With Data (US1, FR-001, FR-009, FR-010, SC-006)

**Goal**: Verify task table display and formatting

**Setup**: Add 3 tasks first:
1. "Buy groceries" / "Milk, eggs, bread"
2. "Write report" / "Q4 summary"
3. "Call dentist" / ""

- [ ] **TC-026**: Select option `1` from main menu
- [ ] **TC-027**: See table title "📝 Your Tasks" in bold
- [ ] **TC-028**: Table has 5 columns: ID, Title, Description, Status, Created
- [ ] **TC-029**: Column headers display in magenta and bold
- [ ] **TC-030**: Table has visible borders in bright blue
- [ ] **TC-031**: All 3 tasks appear in table
- [ ] **TC-032**: Task IDs are right-aligned and in cyan (1, 2, 3)
- [ ] **TC-033**: Task titles display in cyan
- [ ] **TC-034**: Descriptions display correctly (including empty for task 3)
- [ ] **TC-035**: All tasks show "○" status icon in yellow (pending)
- [ ] **TC-036**: Created timestamps show in "YYYY-MM-DD HH:MM" format
- [ ] **TC-037**: Created timestamps display in dim style
- [ ] **TC-038**: Table is properly formatted and aligned
- [ ] **TC-039**: Can distinguish task status within 2 seconds (SC-006)

---

### 6. Mark Task Complete - Happy Path (US3, FR-005, FR-012, T018)

**Goal**: Verify toggling task completion status

**Setup**: Use tasks from previous test

- [ ] **TC-040**: Select option `3` from main menu
- [ ] **TC-041**: See "✅ Mark Task Complete" header in bold
- [ ] **TC-042**: Task table displays first (for reference)
- [ ] **TC-043**: Prompt displays "Task ID:" in cyan
- [ ] **TC-044**: Enter task ID: 1
- [ ] **TC-045**: See success message "✓ Task marked as completed!" in green
- [ ] **TC-046**: Returns to main menu
- [ ] **TC-047**: View tasks (option 1) and verify task 1 shows:
  - Status: "✓" icon in green
  - Title: dimmed style (gray)
- [ ] **TC-048**: Toggle task 1 back to pending (option 3, ID 1)
- [ ] **TC-049**: See success message "✓ Task marked as pending!" in green
- [ ] **TC-050**: View tasks and verify task 1 shows:
  - Status: "○" icon in yellow
  - Title: cyan style (not dimmed)

---

### 7. Mark Task Complete - Edge Cases (SC-004)

**Goal**: Verify error handling for mark complete

- [ ] **TC-051**: Enter non-existent task ID (999)
  - Expected: Red error "✗ Task ID 999 not found."
- [ ] **TC-052**: Enter negative task ID (-1)
  - Expected: Rich IntPrompt validation error (re-prompts for valid integer)
- [ ] **TC-053**: Enter zero task ID (0)
  - Expected: Error or re-prompt (depending on implementation)
- [ ] **TC-054**: Enter non-numeric ID (abc)
  - Expected: Rich IntPrompt validation error (re-prompts)

---

### 8. Update Task - Happy Path (US4, FR-006, T017)

**Goal**: Verify updating task title and description

**Setup**: Use task 2 from previous tests ("Write report" / "Q4 summary")

- [ ] **TC-055**: Select option `4` from main menu
- [ ] **TC-056**: See "✏️ Update Task" header with emoji
- [ ] **TC-057**: Task table displays first (for reference)
- [ ] **TC-058**: Prompt displays "Task ID:" in cyan
- [ ] **TC-059**: Enter task ID: 2
- [ ] **TC-060**: See info messages showing current values:
  - "ℹ Current title: Write report"
  - "ℹ Current description: Q4 summary"
- [ ] **TC-061**: See instruction "Press Enter to keep current value" in dim
- [ ] **TC-062**: Prompt shows "Task title [Write report]:"
- [ ] **TC-063**: Enter new title: "Complete annual report"
- [ ] **TC-064**: Prompt shows "Description (optional) [Q4 summary]:"
- [ ] **TC-065**: Enter new description: "Full year financial summary"
- [ ] **TC-066**: See success message "✓ Task updated successfully!" in green
- [ ] **TC-067**: View tasks and verify task 2 shows new values

---

### 9. Update Task - Partial Updates (FR-006)

**Goal**: Verify updating only title or only description

**Setup**: Use task 3 from previous tests

- [ ] **TC-068**: Update task 3, change title only:
  - Enter new title: "Schedule dentist appointment"
  - Press Enter for description (keep current)
  - Expected: Success, only title changes
- [ ] **TC-069**: Update task 3 again, change description only:
  - Press Enter for title (keep current)
  - Enter new description: "Annual checkup"
  - Expected: Success, only description changes
- [ ] **TC-070**: Update task, press Enter for both fields:
  - Expected: Info message "No changes made."

---

### 10. Update Task - Edge Cases (FR-004, SC-004)

**Goal**: Verify validation for update task

- [ ] **TC-071**: Update with empty title (clear field, press Enter)
  - Expected: Red error "✗ Failed to update task. Title cannot be empty."
- [ ] **TC-072**: Update with whitespace-only title ("   ")
  - Expected: Same error as TC-071
- [ ] **TC-073**: Update with non-existent task ID (999)
  - Expected: Red error "✗ Task ID 999 not found."
- [ ] **TC-074**: Update description to empty (clear field, press Enter)
  - Expected: Success, description becomes empty

---

### 11. Delete Task - Happy Path (US5, FR-007, FR-014, T019)

**Goal**: Verify task deletion with confirmation

**Setup**: Use task 1 from previous tests

- [ ] **TC-075**: Select option `5` from main menu
- [ ] **TC-076**: See "🗑️ Delete Task" header with emoji
- [ ] **TC-077**: Task table displays first (for reference)
- [ ] **TC-078**: Prompt displays "Task ID:" in cyan
- [ ] **TC-079**: Enter task ID: 1
- [ ] **TC-080**: See confirmation prompt "Delete this task? (y/n)" in yellow
- [ ] **TC-081**: Enter: y
- [ ] **TC-082**: See success message "✓ Task deleted successfully!" in green
- [ ] **TC-083**: View tasks and verify task 1 is gone
- [ ] **TC-084**: Verify task ID 1 is never reused (add new task, check ID is not 1)

---

### 12. Delete Task - Confirmation Cancellation (FR-014)

**Goal**: Verify cancelling deletion

**Setup**: Use task 2 from previous tests

- [ ] **TC-085**: Select option `5` from main menu
- [ ] **TC-086**: Enter task ID: 2
- [ ] **TC-087**: See confirmation prompt "Delete this task? (y/n)"
- [ ] **TC-088**: Enter: n
- [ ] **TC-089**: See info message "ℹ Deletion cancelled." in blue
- [ ] **TC-090**: View tasks and verify task 2 still exists

---

### 13. Delete Task - Edge Cases (SC-004)

**Goal**: Verify error handling for delete task

- [ ] **TC-091**: Enter non-existent task ID (999)
  - Expected: Red error "✗ Task ID 999 not found."
- [ ] **TC-092**: Enter invalid confirmation (abc instead of y/n)
  - Expected: Rich Confirm re-prompts until valid y/n entered

---

### 14. Menu Navigation and Exit (FR-019, SC-002)

**Goal**: Verify menu behavior and clean exit

- [ ] **TC-093**: Enter invalid menu choice: 7
  - Expected: Red error "✗ Invalid choice. Please select 1-6."
- [ ] **TC-094**: Enter invalid menu choice: 0
  - Expected: Same error as TC-093
- [ ] **TC-095**: Enter invalid menu choice: abc
  - Expected: Same error as TC-093
- [ ] **TC-096**: Select option `6` (Exit)
- [ ] **TC-097**: See goodbye message "ℹ Goodbye! 👋" in blue with emoji
- [ ] **TC-098**: Application exits cleanly (returns to shell prompt)
- [ ] **TC-099**: No error messages or stack traces on exit
- [ ] **TC-100**: Press Ctrl+C during menu prompt
  - Expected: Clean exit with goodbye message

---

### 15. Visual and UI Quality (FR-009, FR-015, FR-020, SC-003)

**Goal**: Verify overall visual appearance and polish

- [ ] **TC-101**: All success messages use green color with ✓ icon
- [ ] **TC-102**: All error messages use red color with ✗ icon
- [ ] **TC-103**: All info messages use blue color with ℹ icon
- [ ] **TC-104**: Pending tasks use yellow ○ icon
- [ ] **TC-105**: Completed tasks use green ✓ icon
- [ ] **TC-106**: Completed tasks have dimmed title in table
- [ ] **TC-107**: Panels and tables have visible borders
- [ ] **TC-108**: Text is readable with good contrast
- [ ] **TC-109**: Layout is clean with proper spacing
- [ ] **TC-110**: All emojis render correctly (not boxes or question marks)
- [ ] **TC-111**: Interface would receive positive evaluation for UI/UX (SC-003)

---

### 16. Workflow Integration (SC-001, SC-002)

**Goal**: Verify complete user workflows

- [ ] **TC-112**: Complete full workflow in under 60 seconds (SC-001):
  1. Start app
  2. Add task: "Test task"
  3. View tasks
  4. Mark task complete
  5. View updated list
  6. Exit
- [ ] **TC-113**: Test all 5 CRUD operations without errors (SC-002):
  - Add 2 tasks (both succeed)
  - View tasks (both display)
  - Update 1 task (succeeds)
  - Mark 1 task complete (succeeds)
  - Delete 1 task (succeeds)
  - View final state (1 task remaining)

---

### 17. Stress and Edge Cases (SC-005)

**Goal**: Verify handling of large datasets and edge cases

- [ ] **TC-114**: Add 50 tasks with sequential titles ("Task 1", "Task 2", ...)
- [ ] **TC-115**: View all 50 tasks in table
  - Expected: Table displays clearly, scrollable if needed (SC-005)
- [ ] **TC-116**: Mark tasks 1-25 as completed
- [ ] **TC-117**: View mixed list (25 pending yellow, 25 completed green)
  - Expected: Visual distinction is clear
- [ ] **TC-118**: Update task with ID in middle of range (e.g., ID 25)
- [ ] **TC-119**: Delete task with ID in middle of range (e.g., ID 30)
- [ ] **TC-120**: View final state with gaps in ID sequence
  - Expected: No errors, IDs not renumbered

---

### 18. Cross-Platform Testing (FR-016, SC-010)

**Goal**: Verify application works on different terminals and platforms

**Windows**:
- [ ] **TC-121**: Test on Windows Terminal (PowerShell)
- [ ] **TC-122**: Verify colors, emojis, and borders render correctly
- [ ] **TC-123**: Test full workflow (add, view, update, mark, delete, exit)

**macOS**:
- [ ] **TC-124**: Test on Terminal.app
- [ ] **TC-125**: Test on iTerm2
- [ ] **TC-126**: Verify colors, emojis, and borders render correctly
- [ ] **TC-127**: Test full workflow on both terminals

**Linux** (if applicable):
- [ ] **TC-128**: Test on GNOME Terminal or Konsole
- [ ] **TC-129**: Verify colors, emojis, and borders render correctly
- [ ] **TC-130**: Test full workflow

---

### 19. Code Quality Verification (FR-017, SC-008, SC-009)

**Goal**: Verify code meets quality standards

- [ ] **TC-131**: Run `ruff check src/`
  - Expected: Zero violations (SC-008)
- [ ] **TC-132**: Run `ruff format src/ --check`
  - Expected: All files properly formatted
- [ ] **TC-133**: Run `mypy src/`
  - Expected: Type checking passes with strict mode
- [ ] **TC-134**: Verify all functions have type hints
- [ ] **TC-135**: Verify all public functions have docstrings with examples
- [ ] **TC-136**: Verify line length does not exceed 79 characters
- [ ] **TC-137**: Verify no circular dependencies between modules (SC-009):
  - models.py has no imports from other project modules
  - storage.py imports only from models.py
  - operations.py imports from models.py and storage.py
  - ui.py imports only from models.py
  - main.py imports from all modules

---

## Test Summary

**Total Test Cases**: 137

**Required for Release**:
- [ ] All functional tests (TC-001 to TC-120) pass
- [ ] At least one cross-platform test passes (TC-121 to TC-130)
- [ ] All code quality checks pass (TC-131 to TC-137)

**Pass Criteria**: 100% of executed tests must pass with zero crashes or errors.

---

## Notes for Testers

1. **Data Persistence**: Remember that all data is lost when the app exits (Phase I limitation)
2. **ID Sequence**: Task IDs are sequential and never reused after deletion
3. **Color Support**: Use a modern terminal that supports ANSI colors and Unicode emojis
4. **Rich Version**: Ensure `rich>=13.7.0` is installed for consistent behavior
5. **Python Version**: Tests assume Python 3.13+; behavior may vary on older versions

---

## Bug Report Template

If you find a bug, please report with:

```
**TC Number**: TC-XXX
**Description**: [What went wrong]
**Steps to Reproduce**:
1. [Step 1]
2. [Step 2]
**Expected**: [What should happen]
**Actual**: [What actually happened]
**Environment**: [OS, Terminal, Python version]
**Screenshot**: [If applicable]
```

---

**Last Updated**: 2025-01-01
**Version**: Phase I (Polished CLI Edition)
