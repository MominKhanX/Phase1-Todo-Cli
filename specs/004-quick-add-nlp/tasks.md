# Implementation Tasks: Quick Add Bar with Natural Language Parsing

**Feature Branch**: `004-quick-add-nlp`
**Created**: 2026-02-03
**Status**: Ready for Implementation
**Plan Reference**: [plan.md](./plan.md)
**Spec Reference**: [spec.md](./spec.md)

---

## Task Summary

| Phase | Tasks | Priority | Description |
|-------|-------|----------|-------------|
| Phase 1: Core UI | T01-T03 | P1 | Basic floating quick add bar |
| Phase 2: Parsing | T04-T08 | P1 | Natural language parsing utilities |
| Phase 3: Integration | T09-T11 | P1 | Connect parsing to component |
| Phase 4: Polish | T12-T15 | P2 | Edge cases, mobile, UX polish |

**Total Tasks**: 15
**Estimated Implementation Order**: T01 → T02 → T03 → T04 → T05 → T06 → T07 → T08 → T09 → T10 → T11 → T12 → T13 → T14 → T15

---

## Phase 1: Core Quick Add Bar UI

### T01: Create QuickAddBar Component Shell

**Priority**: P1
**Effort**: Low
**Dependencies**: None

**Description**:
- Create new file `frontend/components/QuickAddBar.tsx`
- Implement basic React component with fixed bottom positioning
- Add text input field with placeholder
- Add "Add" submit button
- Style with Tailwind: fixed bottom, white bg, shadow, responsive width

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (create)

**Test Steps**:
1. Import QuickAddBar in a test page and verify it renders
2. Check that the bar is fixed at the bottom of the viewport
3. Verify input field accepts text and button is clickable

**Acceptance Criteria**:
- [x] Component renders without errors
- [x] Bar is fixed at bottom with `position: fixed`
- [x] Input has placeholder "Add a task..."
- [x] Button displays "Add" text

---

### T02: Connect QuickAddBar to Task Creation API

**Priority**: P1
**Effort**: Medium
**Dependencies**: T01

**Description**:
- Import `tasksApi` from `@/lib/api`
- Add `userId` prop or get from auth context
- Implement `handleSubmit` function that calls `tasksApi.create()`
- Add form submission on Enter key press
- Add form submission on button click
- Pass `onTaskCreated` callback prop for parent refresh

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Type "Test task" and press Enter - verify API call is made
2. Type "Another task" and click Add button - verify API call is made
3. Check network tab for POST request to `/api/{userId}/tasks`

**Acceptance Criteria**:
- [x] Enter key triggers task creation
- [x] Button click triggers task creation
- [x] API receives `{ title: "typed text", priority: 4 }`
- [x] `onTaskCreated` callback is invoked on success

---

### T03: Integrate QuickAddBar into Dashboard

**Priority**: P1
**Effort**: Low
**Dependencies**: T02

**Description**:
- Import QuickAddBar in `frontend/app/dashboard/page.tsx`
- Add QuickAddBar below TaskList component
- Pass `userId` from auth context
- Connect `onTaskCreated` to task list refresh (mutate)
- Add bottom padding to task list to prevent overlap with bar

**Affected Files**:
- `frontend/app/dashboard/page.tsx` (modify)

**Test Steps**:
1. Navigate to dashboard - verify QuickAddBar appears at bottom
2. Create a task via QuickAddBar - verify it appears in task list immediately
3. Scroll task list - verify bar stays fixed at bottom

**Acceptance Criteria**:
- [x] QuickAddBar visible on dashboard page
- [x] New tasks appear in list without page refresh
- [x] Task list content doesn't overlap with bar
- [x] Bar stays fixed while scrolling

---

## Phase 2: Natural Language Parsing Utilities

### T04: Create Parser Module with ParsedTask Interface

**Priority**: P1
**Effort**: Low
**Dependencies**: None

**Description**:
- Create new file `frontend/lib/quickAddParser.ts`
- Define `ParsedTask` interface with title, due_at, priority, tags
- Export interface for use in components
- Add module documentation comment

**Affected Files**:
- `frontend/lib/quickAddParser.ts` (create)

**Test Steps**:
1. Import ParsedTask in another file - verify no TypeScript errors
2. Create a ParsedTask object - verify all fields are typed correctly

**Acceptance Criteria**:
- [x] File created with proper exports
- [x] ParsedTask interface has: title (string), due_at (Date | null), priority (number), tags (string[])
- [x] No TypeScript errors on import

---

### T05: Implement Priority Parser

**Priority**: P1
**Effort**: Low
**Dependencies**: T04

**Description**:
- Add `PRIORITY_PATTERN` regex: `/\b[pP]([1-4])\b/`
- Implement `parsePriority(input: string)` function
- Return `{ priority: number, remaining: string }`
- Handle case insensitivity (p1, P1, p2, P2, etc.)
- Default to priority 4 when no match

**Affected Files**:
- `frontend/lib/quickAddParser.ts` (modify)

**Test Steps**:
1. `parsePriority("Task p1")` → `{ priority: 1, remaining: "Task" }`
2. `parsePriority("Task P2")` → `{ priority: 2, remaining: "Task" }`
3. `parsePriority("Task")` → `{ priority: 4, remaining: "Task" }`

**Acceptance Criteria**:
- [x] Extracts p1/p2/p3/p4 correctly
- [x] Case insensitive matching
- [x] Removes priority from remaining string
- [x] Defaults to 4 when no priority found

---

### T06: Implement Tag Parser

**Priority**: P1
**Effort**: Low
**Dependencies**: T04

**Description**:
- Add `TAG_PATTERN` regex: `/#([\w-]+)/g`
- Implement `parseTags(input: string)` function
- Return `{ tags: string[], remaining: string }`
- Extract all hashtags from input
- Support hyphenated tags (e.g., #work-life)

**Affected Files**:
- `frontend/lib/quickAddParser.ts` (modify)

**Test Steps**:
1. `parseTags("Task #work")` → `{ tags: ["work"], remaining: "Task" }`
2. `parseTags("Task #work #urgent")` → `{ tags: ["work", "urgent"], remaining: "Task" }`
3. `parseTags("Task #work-life")` → `{ tags: ["work-life"], remaining: "Task" }`

**Acceptance Criteria**:
- [x] Extracts single tag correctly
- [x] Extracts multiple tags correctly
- [x] Handles hyphenated tags
- [x] Removes tags from remaining string

---

### T07: Implement Date Parser

**Priority**: P1
**Effort**: High
**Dependencies**: T04

**Description**:
- Import date-fns functions: `addDays`, `nextDay`, `setHours`, `setMinutes`
- Define `DATE_PATTERNS` array with pattern/handler pairs
- Implement `parseDate(input: string)` function
- Support patterns: "today", "tomorrow", "next week", "next Monday", "in X days", times (3pm)
- Return `{ date: Date | null, remaining: string }`
- Add `dayNameToNumber()` helper function

**Affected Files**:
- `frontend/lib/quickAddParser.ts` (modify)

**Test Steps**:
1. `parseDate("Task tomorrow")` → date is tomorrow
2. `parseDate("Task next Monday")` → date is next Monday
3. `parseDate("Task in 3 days")` → date is 3 days from now
4. `parseDate("Meeting at 3pm")` → date is today at 3:00 PM

**Acceptance Criteria**:
- [x] Parses "today" and "tomorrow"
- [x] Parses "next [day]" patterns
- [x] Parses "in X days/weeks" patterns
- [x] Parses time expressions (3pm, 15:00)
- [x] Returns null for unrecognized patterns

---

### T08: Implement Main parseQuickAdd Orchestrator

**Priority**: P1
**Effort**: Medium
**Dependencies**: T05, T06, T07

**Description**:
- Implement `parseQuickAdd(input: string): ParsedTask` function
- Call parsers in order: priority → tags → date
- Collect results into ParsedTask object
- Clean up title: collapse whitespace, trim
- Fallback: if title is empty after parsing, use original input

**Affected Files**:
- `frontend/lib/quickAddParser.ts` (modify)

**Test Steps**:
1. `parseQuickAdd("Buy milk tomorrow p1 #shopping")` → all fields parsed
2. `parseQuickAdd("Simple task")` → title only, defaults for rest
3. `parseQuickAdd("p1 #work tomorrow")` → fallback to original as title

**Acceptance Criteria**:
- [x] Combines all parsers correctly
- [x] Returns complete ParsedTask object
- [x] Handles complex inputs like "Buy milk tomorrow p1 #shopping"
- [x] Falls back gracefully when title would be empty

---

## Phase 3: Parser Integration

### T09: Integrate Parser into QuickAddBar

**Priority**: P1
**Effort**: Medium
**Dependencies**: T08, T02

**Description**:
- Import `parseQuickAdd` from `@/lib/quickAddParser`
- Modify `handleSubmit` to use parser
- Pass parsed title, priority, due_at to API
- Convert Date to ISO string for API

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Type "Call mom tomorrow p1" - verify task created with tomorrow's date and P1
2. Type "Email boss #work" - verify task created with correct title
3. Check API request payload matches parsed values

**Acceptance Criteria**:
- [x] Parser is called on submit
- [x] Parsed fields sent to API correctly
- [x] Date converted to ISO string
- [x] Priority defaults to 4 when not specified

---

### T10: Add Toast Feedback for Success/Error

**Priority**: P1
**Effort**: Low
**Dependencies**: T09

**Description**:
- Import `useToast` hook from existing Toast component
- Add success toast on task creation: "Task created!"
- Add error toast on failure: "Failed to create task"
- Clear input field on success
- Preserve input field on error

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Create task successfully - verify success toast appears
2. Simulate network error - verify error toast appears
3. After success - verify input is cleared
4. After error - verify input text is preserved

**Acceptance Criteria**:
- [x] Success toast shows on task creation
- [x] Error toast shows on failure
- [x] Input clears after successful creation
- [x] Input preserved after error for retry

---

### T11: Store Tags in Description Field

**Priority**: P2
**Effort**: Low
**Dependencies**: T09

**Description**:
- Modify API call to include tags in description
- Format: JSON string `{"tags": ["work", "urgent"]}`
- Only add description if tags array is non-empty
- Keep existing description handling if present

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Create task "Email boss #work #urgent" - check description in DB/API
2. Create task "Simple task" (no tags) - verify description is null/empty
3. Verify tags are stored as JSON in description

**Acceptance Criteria**:
- [x] Tags stored as JSON in description field
- [x] No description added when no tags
- [x] JSON format: `{"tags": ["tag1", "tag2"]}`

---

## Phase 4: Polish & Edge Cases

### T12: Handle Empty and Whitespace Input

**Priority**: P2
**Effort**: Low
**Dependencies**: T09

**Description**:
- Add validation in handleSubmit for empty input
- Trim input before checking
- Return early (no-op) if input is empty or whitespace only
- No error message needed - just silent no-op

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Press Enter with empty input - verify nothing happens
2. Type only spaces and press Enter - verify nothing happens
3. No API call should be made, no error toast

**Acceptance Criteria**:
- [x] Empty input does nothing on submit
- [x] Whitespace-only input does nothing
- [x] No error shown for empty input
- [x] No API call made

---

### T13: Add Loading State During Submission

**Priority**: P2
**Effort**: Low
**Dependencies**: T10

**Description**:
- Add `isSubmitting` state to component
- Disable input and button during submission
- Show loading indicator on button (text "Adding..." or spinner)
- Re-enable form after success or error

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. Submit task - verify button shows loading state
2. During submission - verify input is disabled
3. After completion - verify form is re-enabled

**Acceptance Criteria**:
- [x] Button shows loading state during API call
- [x] Input disabled during submission
- [x] Form re-enabled after success
- [x] Form re-enabled after error

---

### T14: Add Placeholder with Example Syntax

**Priority**: P2
**Effort**: Low
**Dependencies**: T03

**Description**:
- Update input placeholder to show example syntax
- Placeholder text: `Add a task... "Buy milk tomorrow p1 #shopping"`
- Ensure placeholder is readable (proper color contrast)
- Consider shorter placeholder on mobile

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)

**Test Steps**:
1. View empty input - verify placeholder shows example
2. Start typing - verify placeholder disappears
3. Clear input - verify placeholder returns

**Acceptance Criteria**:
- [x] Placeholder shows syntax example
- [x] Placeholder is readable (gray text)
- [x] Placeholder disappears when typing

---

### T15: Ensure Mobile Responsiveness

**Priority**: P2
**Effort**: Medium
**Dependencies**: T03

**Description**:
- Test and adjust styles for mobile viewports (375px+)
- Ensure bar doesn't get hidden behind keyboard
- Add appropriate padding/margins for touch targets
- Ensure button is touch-friendly (min 44px tap target)
- Add bottom padding to dashboard content to account for bar height

**Affected Files**:
- `frontend/components/QuickAddBar.tsx` (modify)
- `frontend/app/dashboard/page.tsx` (modify - add bottom padding)

**Test Steps**:
1. View on 375px viewport - verify bar is visible and usable
2. Tap input on mobile - verify keyboard doesn't hide bar
3. Verify button is easily tappable (44px minimum)

**Acceptance Criteria**:
- [x] Bar visible on mobile viewports
- [x] Input and button are touch-friendly
- [x] Task list content has bottom padding for bar
- [x] Bar remains accessible when keyboard is open

---

## Task Dependency Graph

```
T01 (Component Shell)
 └── T02 (API Connection)
      └── T03 (Dashboard Integration)
           └── T14 (Placeholder)
           └── T15 (Mobile)

T04 (Parser Module)
 ├── T05 (Priority Parser)
 ├── T06 (Tag Parser)
 └── T07 (Date Parser)
      └── T08 (Main Orchestrator)
           └── T09 (Parser Integration)
                ├── T10 (Toast Feedback)
                │    └── T13 (Loading State)
                ├── T11 (Tags in Description)
                └── T12 (Empty Input)
```

---

## Implementation Commands

```bash
# Implement Phase 1 (Core UI)
/sp.implement T01-T03

# Implement Phase 2 (Parsing)
/sp.implement T04-T08

# Implement Phase 3 (Integration)
/sp.implement T09-T11

# Implement Phase 4 (Polish)
/sp.implement T12-T15

# Or implement all at once
/sp.implement T01-T15
```

---

## Test Examples for Manual Verification

| Input | Expected Task |
|-------|---------------|
| `Buy milk` | title: "Buy milk", priority: 4, no date |
| `Fix bug p1` | title: "Fix bug", priority: 1, no date |
| `Call mom tomorrow` | title: "Call mom", priority: 4, date: tomorrow |
| `Email boss #work` | title: "Email boss", priority: 4, tags: ["work"] |
| `Meeting next Monday p2 #team` | title: "Meeting", priority: 2, date: next Monday, tags: ["team"] |
| `Buy milk tomorrow p1 #groceries` | title: "Buy milk", priority: 1, date: tomorrow, tags: ["groceries"] |
| `Submit report in 3 days p2 #deadline #work` | title: "Submit report", priority: 2, date: +3 days, tags: ["deadline", "work"] |

---

**Ready for**: `/sp.implement T01-T03` to start Phase 1
