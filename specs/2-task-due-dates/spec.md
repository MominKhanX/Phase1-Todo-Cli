# Feature Specification: Task Due Dates & Relative Time Display

**Feature Branch**: `2-task-due-dates`
**Created**: 2026-01-15
**Status**: Draft
**Input**: User description: "Add Due Dates & Relative Time Display to Tasks – Todoist-Level Feature"

## Overview

Enhance the existing todo web application with professional due date functionality that makes tasks feel actionable, urgent, and visually clear. Users can set optional due dates with times, see smart relative time displays with color-coded urgency, and have tasks automatically sorted by urgency.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Set Due Date on New Task (Priority: P1)

As a user creating a task, I want to optionally set a due date and time so that I can track when tasks need to be completed.

**Why this priority**: Core functionality - without the ability to set due dates, the entire feature has no value. This is the foundation for all other stories.

**Independent Test**: Can be fully tested by creating a task with a due date selected from the date picker and verifying it persists after page refresh.

**Acceptance Scenarios**:

1. **Given** I am on the Add Task form, **When** I click the due date field, **Then** I see a calendar-based date picker with time selection
2. **Given** the date picker is open, **When** I select a date and time, **Then** the selected date/time appears in human-readable format (e.g., "Jan 20, 2026 at 5:00 PM")
3. **Given** I have selected a due date, **When** I save the task, **Then** the due date is persisted and visible when I view the task
4. **Given** I am creating a task, **When** I choose not to set a due date, **Then** the task saves successfully without a due date

---

### User Story 2 - View Relative Time Display (Priority: P1)

As a user viewing my task list, I want to see relative time indicators with color coding so that I can immediately understand task urgency.

**Why this priority**: Equal to P1 - the visual display is what makes due dates actionable. Without clear visual feedback, users cannot benefit from setting due dates.

**Independent Test**: Can be tested by creating tasks with various due dates (overdue, today, tomorrow, future) and verifying correct relative time text and color display.

**Acceptance Scenarios**:

1. **Given** a task is overdue by 2 days, **When** I view the task list, **Then** I see "Overdue 2 days" in red text
2. **Given** a task is due today at 5pm, **When** I view the task list, **Then** I see "Today at 5:00 PM" in yellow/amber text
3. **Given** a task is due tomorrow, **When** I view the task list, **Then** I see "Tomorrow" or "Tomorrow at HH:MM" in blue text
4. **Given** a task is due in 5 days, **When** I view the task list, **Then** I see "In 5 days" in gray text
5. **Given** a task has no due date, **When** I view the task list, **Then** I see no due date indicator or subtle "No due date" text

---

### User Story 3 - Edit Due Date on Existing Task (Priority: P1)

As a user, I want to modify or remove the due date on an existing task so that I can adjust my schedule as priorities change.

**Why this priority**: Essential CRUD operation - users must be able to update due dates as circumstances change.

**Independent Test**: Can be tested by editing a task, changing its due date, saving, and verifying the new date appears correctly.

**Acceptance Scenarios**:

1. **Given** a task has a due date, **When** I edit the task and select a new date, **Then** the due date updates to the new value
2. **Given** a task has a due date, **When** I edit the task and clear the due date field, **Then** the task saves without a due date
3. **Given** a task has no due date, **When** I edit the task and add a due date, **Then** the due date is added successfully

---

### User Story 4 - Automatic Task Sorting by Urgency (Priority: P2)

As a user viewing my tasks, I want tasks automatically sorted by urgency so that overdue and upcoming tasks appear first.

**Why this priority**: Enhances usability but not strictly required for MVP. Users can still benefit from due dates without automatic sorting.

**Independent Test**: Can be tested by creating multiple tasks with different due dates and verifying the sort order matches: overdue first, then upcoming by date, then tasks without due dates.

**Acceptance Scenarios**:

1. **Given** I have tasks with various due dates, **When** I view the task list, **Then** overdue tasks appear at the top
2. **Given** I have overdue and upcoming tasks, **When** I view the task list, **Then** upcoming tasks are sorted by due date (earliest first) after overdue tasks
3. **Given** I have tasks with and without due dates, **When** I view the task list, **Then** tasks without due dates appear at the bottom

---

### User Story 5 - Mobile-Friendly Date Selection (Priority: P2)

As a mobile user, I want the date picker to work smoothly on my device so that I can set due dates without frustration.

**Why this priority**: Important for responsive design compliance but desktop experience is acceptable MVP.

**Independent Test**: Can be tested by opening the date picker on a mobile device (or narrow viewport) and successfully selecting a date/time.

**Acceptance Scenarios**:

1. **Given** I am on a mobile device (375px width), **When** I tap the due date field, **Then** a mobile-optimized date picker appears (bottom sheet or native picker)
2. **Given** the mobile date picker is open, **When** I select a date and time, **Then** I can easily tap to confirm selection
3. **Given** I am on mobile, **When** I use the date picker, **Then** it does not cause horizontal scrolling or layout issues

---

### User Story 6 - Visual Distinction for Overdue Tasks (Priority: P2)

As a user with overdue tasks, I want them to stand out visually so that I immediately notice tasks that need attention.

**Why this priority**: Enhances the urgency communication but relative time text alone provides basic functionality.

**Independent Test**: Can be tested by creating an overdue task and verifying it has distinct visual styling (bold, colored background, or prominent position).

**Acceptance Scenarios**:

1. **Given** a task is overdue, **When** I view the task list, **Then** the task has visually distinct styling (red accent, bold text, or highlighted border)
2. **Given** multiple overdue tasks exist, **When** I view the task list, **Then** all overdue tasks are grouped at the top with clear visual distinction

---

### Edge Cases

- **Timezone handling**: Due dates should display in the user's local timezone while being stored in UTC
- **Same-day due date**: A task due later today should show "Today at HH:MM" (yellow), not "In X hours"
- **Just became overdue**: A task that became overdue 1 minute ago should show "Overdue" (red) immediately
- **Far future dates**: Tasks due more than 30 days out should show the actual date (e.g., "Mar 15") rather than "In 45 days"
- **Midnight due date**: A task due at midnight should be treated as due at the end of that day
- **Completed tasks with due dates**: Completed tasks should still show their due date but with muted styling

## Requirements *(mandatory)*

### Functional Requirements

#### Data & Storage
- **FR-001**: System MUST support an optional due date/time field on tasks (nullable timestamp)
- **FR-002**: System MUST store due dates in UTC format
- **FR-003**: System MUST display due dates in the user's local timezone
- **FR-004**: System MUST persist due dates across sessions (database storage)

#### Task Creation & Editing
- **FR-005**: System MUST provide a calendar-based date picker when setting due dates
- **FR-006**: System MUST allow users to select both date and time for due dates
- **FR-007**: System MUST allow users to create tasks without setting a due date
- **FR-008**: System MUST allow users to clear an existing due date when editing
- **FR-009**: System MUST pre-fill the date picker with existing due date when editing a task

#### Display & Visualization
- **FR-010**: System MUST display relative time for due dates (e.g., "Today", "Tomorrow", "In 3 days", "Overdue 2 days")
- **FR-011**: System MUST use color coding for urgency: red (overdue), yellow/amber (today), blue (tomorrow), gray (future/none)
- **FR-012**: System MUST show the actual time for tasks due today or tomorrow (e.g., "Today at 5:00 PM")
- **FR-013**: System MUST show actual date for tasks more than 30 days away

#### Sorting & Organization
- **FR-014**: System MUST sort tasks with overdue tasks appearing first
- **FR-015**: System MUST sort upcoming tasks by due date (earliest first) after overdue tasks
- **FR-016**: System MUST place tasks without due dates at the bottom of the list

#### Responsiveness
- **FR-017**: Date picker MUST be fully functional on mobile devices (minimum 375px width)
- **FR-018**: Date picker MUST not cause layout issues or horizontal scrolling on mobile

#### Backward Compatibility
- **FR-019**: All existing task features (add, edit, delete, complete, toggle) MUST continue working unchanged
- **FR-020**: Existing tasks without due dates MUST remain functional

### Key Entities

- **Task** (extended): Existing task entity with new optional `due_at` attribute representing the due date and time
- **Due Date Display**: Computed representation including relative text, color category, and formatted time string

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can set a due date on a new task within 3 taps/clicks (open picker, select date, confirm)
- **SC-002**: Users can identify overdue tasks within 1 second of viewing the task list (visual distinction)
- **SC-003**: Relative time display updates correctly when viewing the app across day boundaries
- **SC-004**: 100% of existing task functionality remains operational after feature implementation
- **SC-005**: Date picker is fully usable on mobile devices with 375px viewport width
- **SC-006**: Users can complete the full due date workflow (set, view, edit, clear) without errors
- **SC-007**: Task sort order reflects urgency (overdue → upcoming → undated) consistently
- **SC-008**: Color coding is visually distinguishable for users (distinct hues for each urgency level)

## Scope

### In Scope
- Due date/time selection via calendar picker
- Relative time display with color coding
- Automatic sorting by urgency
- Mobile-responsive date picker
- Edit and clear due dates
- Backward compatibility with existing tasks

### Out of Scope (Future Features)
- Recurring/repeating tasks
- Push notifications or reminders
- Natural language due date parsing (e.g., "tomorrow", "next week")
- Due date filtering or search
- Calendar view of tasks
- Time zone selection (uses browser/system timezone)

## Assumptions

- Users have JavaScript enabled (required for date picker)
- User's device has accurate system time and timezone settings
- The existing task list infrastructure can accommodate sort order changes
- Color vision accessibility is addressed through text labels alongside color coding
- Tasks due at midnight are considered due at the end of that day (23:59:59)
