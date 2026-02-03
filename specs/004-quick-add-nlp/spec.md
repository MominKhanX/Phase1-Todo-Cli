# Feature Specification: Quick Add Bar with Natural Language Parsing

**Feature Branch**: `004-quick-add-nlp`
**Created**: 2026-02-03
**Status**: Draft
**Input**: User description: "Add Quick Add Bar & Natural Language Parsing – Todoist-Level Feature"

---

## Overview

Enhance the todo web app with a floating quick-add input bar that supports natural language parsing. Users can type "Buy milk tomorrow #shopping p1" and the system automatically extracts the title, due date, priority, and tags—creating tasks instantly without navigating to a form.

**Target Audience**: Power users who value speed and efficiency in task management.

---

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Quick Task Entry (Priority: P1)

As a user, I want to quickly add a task by typing in a floating input bar so that I can capture tasks without interrupting my workflow.

**Why this priority**: Core feature that delivers immediate value. Without the quick entry bar, the feature has no purpose.

**Independent Test**: Can be fully tested by typing a simple task title (e.g., "Buy groceries") and pressing Enter. Task should be created and appear in the list.

**Acceptance Scenarios**:

1. **Given** I am logged in and viewing my tasks, **When** I type "Buy groceries" in the quick add bar and press Enter, **Then** a new task titled "Buy groceries" is created with default priority (P4) and no due date.

2. **Given** I have typed text in the quick add bar, **When** I press Enter, **Then** the input field clears and shows success feedback.

3. **Given** the quick add bar is visible, **When** I click/tap on it, **Then** it receives focus for immediate typing.

---

### User Story 2 - Natural Language Date Parsing (Priority: P1)

As a user, I want to type due dates in natural language (tomorrow, next week, Monday) so that I don't need to use a date picker for simple dates.

**Why this priority**: Date parsing is the core "magic" that differentiates this from a basic input. Critical for the Todoist-level experience.

**Independent Test**: Can be tested by typing "Call mom tomorrow" and verifying the task is created with tomorrow's date.

**Acceptance Scenarios**:

1. **Given** I type "Call mom tomorrow" in the quick add bar, **When** I press Enter, **Then** a task titled "Call mom" is created with due date set to tomorrow.

2. **Given** I type "Submit report next Monday" in the quick add bar, **When** I press Enter, **Then** a task titled "Submit report" is created with due date set to next Monday.

3. **Given** I type "Meeting at 3pm" in the quick add bar, **When** I press Enter, **Then** a task titled "Meeting" is created with due date set to today at 3:00 PM.

4. **Given** I type "Review code in 3 days" in the quick add bar, **When** I press Enter, **Then** a task titled "Review code" is created with due date set to 3 days from now.

---

### User Story 3 - Priority Parsing (Priority: P1)

As a user, I want to set task priority by typing p1/p2/p3/p4 so that I can quickly assign urgency without extra clicks.

**Why this priority**: Directly integrates with the existing priority feature (Feature 3) and is a key power-user feature.

**Independent Test**: Can be tested by typing "Fix bug p1" and verifying the task is created with P1 priority.

**Acceptance Scenarios**:

1. **Given** I type "Fix critical bug p1" in the quick add bar, **When** I press Enter, **Then** a task titled "Fix critical bug" is created with priority P1.

2. **Given** I type "Review docs P2" in the quick add bar (uppercase P), **When** I press Enter, **Then** a task titled "Review docs" is created with priority P2 (case insensitive).

3. **Given** I type "Buy snacks" (no priority specified), **When** I press Enter, **Then** a task is created with default priority P4.

---

### User Story 4 - Tag Extraction (Priority: P2)

As a user, I want to add tags using #hashtags so that I can organize tasks while creating them.

**Why this priority**: Tags add organizational value but the core task creation works without them. Future enhancement path.

**Independent Test**: Can be tested by typing "Email boss #work #urgent" and verifying tags are extracted.

**Acceptance Scenarios**:

1. **Given** I type "Email boss #work #urgent" in the quick add bar, **When** I press Enter, **Then** a task titled "Email boss" is created with tags "work" and "urgent" stored.

2. **Given** I type "Buy milk #shopping" in the quick add bar, **When** I press Enter, **Then** a task titled "Buy milk" is created with tag "shopping".

---

### User Story 5 - Combined Parsing (Priority: P1)

As a user, I want to combine all parsing features in a single input so that I can express everything about a task naturally.

**Why this priority**: This is the "wow" factor that showcases the full parsing capability.

**Independent Test**: Can be tested with complex input "Call mom tomorrow p1 #personal" and verifying all fields are correctly parsed.

**Acceptance Scenarios**:

1. **Given** I type "Call mom tomorrow p1 #personal" in the quick add bar, **When** I press Enter, **Then** a task is created with title "Call mom", due date tomorrow, priority P1, and tag "personal".

2. **Given** I type "Submit report next Friday p2 #work #deadline" in the quick add bar, **When** I press Enter, **Then** all components are correctly parsed and the task is created.

---

### User Story 6 - Mobile-Friendly Quick Add (Priority: P2)

As a mobile user, I want the quick add bar to be keyboard-friendly and not obstruct the task list so that I can add tasks efficiently on my phone.

**Why this priority**: Mobile responsiveness is important but core functionality must work first.

**Independent Test**: Can be tested by using the feature on a mobile viewport (375px) and verifying usability.

**Acceptance Scenarios**:

1. **Given** I am on a mobile device, **When** I tap the quick add bar, **Then** the keyboard opens and I can type immediately.

2. **Given** I am on a mobile device with the keyboard open, **When** I view the quick add bar, **Then** it remains visible and accessible above the keyboard.

---

### Edge Cases

- **Empty input**: Pressing Enter with empty or whitespace-only input should do nothing (no error, no task created).
- **Only modifiers**: Input like "p1 #work tomorrow" with no actual title should either reject or use the modifiers as the title (graceful handling).
- **Invalid date words**: Input like "Buy milk yestermonth" should not crash; the unrecognized date word becomes part of the title.
- **Multiple priorities**: Input like "Task p1 p2" should use the first recognized priority (p1).
- **Network failure**: If task creation fails, show an error message and preserve the input text so the user can retry.
- **Special characters**: Tags like "#work-life" or "#C++" should be handled gracefully.

---

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST display a floating quick-add input bar that is always visible on the task dashboard.
- **FR-002**: System MUST create a task when the user presses Enter with valid input text.
- **FR-003**: System MUST parse natural language date expressions including: "today", "tomorrow", "next week", "next [day name]", "in X days", "[time] (e.g., 3pm, 15:00)".
- **FR-004**: System MUST parse priority indicators (p1, p2, p3, p4) case-insensitively and set the corresponding task priority.
- **FR-005**: System MUST extract hashtags (#word) from input and store them as task tags.
- **FR-006**: System MUST remove parsed elements (date, priority, tags) from the input to form a clean task title.
- **FR-007**: System MUST default to priority P4 when no priority is specified.
- **FR-008**: System MUST default to no due date when no date expression is recognized.
- **FR-009**: System MUST clear the input field and show success feedback after successful task creation.
- **FR-010**: System MUST preserve input text and show error feedback if task creation fails.
- **FR-011**: System MUST integrate with the existing task creation endpoint (no new backend required).
- **FR-012**: System MUST be responsive and usable on mobile devices (minimum 375px viewport).
- **FR-013**: System MUST support keyboard navigation (focus on input, Enter to submit).
- **FR-014**: System MUST NOT break existing task CRUD functionality.

### Key Entities

- **ParsedTask**: Represents the result of parsing quick-add input
  - title: The cleaned task title after removing parsed elements
  - due_at: Extracted due date/time (optional)
  - priority: Extracted priority 1-4 (default 4)
  - tags: List of extracted hashtags (optional)

---

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create a task with natural language input in under 5 seconds (type + Enter).
- **SC-002**: Date expressions (tomorrow, next week, Monday) are correctly parsed 95% of the time.
- **SC-003**: Priority and tag extraction works correctly 100% of the time for valid input patterns.
- **SC-004**: Quick add bar is visible and functional on mobile viewports (375px and above).
- **SC-005**: Zero regressions in existing task creation flow via the modal form.
- **SC-006**: Input field clears and shows feedback within 500ms of pressing Enter.
- **SC-007**: 100% of created tasks appear immediately in the task list without page refresh.
- **SC-008**: Error states are clearly communicated and input is preserved for retry.

---

## Scope

### In Scope

- Floating quick-add input bar component
- Natural language parsing for dates (relative dates, day names, times)
- Priority extraction (p1-p4)
- Hashtag/tag extraction
- Integration with existing create task endpoint
- Success/error feedback
- Mobile responsiveness
- Keyboard accessibility

### Out of Scope (Future Enhancements)

- Advanced NLP or AI-powered parsing
- Recurring task syntax ("every Monday")
- Project assignment in quick add
- @mention parsing for collaboration
- Voice input
- Offline support with sync

---

## Assumptions

1. The existing task creation endpoint accepts tags as an optional field (or tags will be stored in the description if not supported).
2. Date-fns library is already available in the frontend for date manipulation.
3. The quick add bar will be positioned at the bottom of the viewport on desktop and mobile.
4. Users prefer speed over complex UI; no preview or confirmation before task creation.
5. Parsing will be best-effort; unrecognized patterns gracefully fall through to the title.
6. Tags are stored but may not be displayed/filtered in the current version (tag filtering is out of scope).

---

## Dependencies

- **Feature 3 (Task Priorities)**: Priority field must exist in Task model and API.
- **Existing Create Task API**: Must support title, description, due_at, priority fields.
- **date-fns library**: For date parsing and manipulation.

---

## Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Date parsing edge cases | Medium | Comprehensive test suite, graceful fallback to title |
| Mobile keyboard overlap | Medium | Test on multiple devices, use proper viewport handling |
| User confusion about syntax | Low | Placeholder text with example, optional help tooltip |
