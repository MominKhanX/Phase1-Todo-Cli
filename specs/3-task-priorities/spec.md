# Feature Specification: Task Priorities (P1-P4) with Colored Flags & Sorting

**Feature Branch**: `3-task-priorities`
**Created**: 2026-01-16
**Status**: Draft
**Input**: User description: "Add Priorities (P1–P4) with Colored Flags & Sorting – Todoist-Level Feature"

---

## Overview

Add professional priority levels (P1 high → P4 low) to tasks with visual urgency indicators and automatic sorting. This feature enhances task management by allowing users to quickly identify and focus on their most important tasks through colored flag badges and priority-based list ordering.

**Target Audience**: Productivity power-users who value visual clarity, quick scanning, and task prioritization.

---

## User Scenarios & Testing

### User Story 1 - Set Task Priority (Priority: P1)

As a user creating or editing a task, I want to assign a priority level (P1-P4) so that I can indicate the task's importance and urgency.

**Why this priority**: Core feature enabling all priority functionality. Without priority assignment, no other priority features work.

**Independent Test**: Can be fully tested by creating a task with P1 priority and verifying it persists after page refresh.

**Acceptance Scenarios**:

1. **Given** a user is creating a new task, **When** they select P1 from the priority selector, **Then** the task is created with priority P1 and saved to the database.
2. **Given** a user is editing an existing task, **When** they change the priority from P4 to P2, **Then** the task's priority is updated and persists.
3. **Given** a user is creating a task, **When** they don't select any priority, **Then** the task defaults to P4 (lowest priority).

---

### User Story 2 - View Priority Badge (Priority: P1)

As a user viewing the task list, I want to see colored priority badges next to task titles so that I can quickly scan and identify high-priority tasks.

**Why this priority**: Essential for visual urgency hierarchy - the primary user value of this feature.

**Independent Test**: Can be tested by viewing a task with P1 priority and verifying the red flag badge displays correctly.

**Acceptance Scenarios**:

1. **Given** a task has priority P1, **When** viewing the task list, **Then** a red flag badge with "P1" displays next to the task title.
2. **Given** a task has priority P2, **When** viewing the task list, **Then** an orange flag badge with "P2" displays.
3. **Given** a task has priority P3, **When** viewing the task list, **Then** a blue flag badge with "P3" displays.
4. **Given** a task has priority P4, **When** viewing the task list, **Then** a gray (subtle) flag badge with "P4" displays.

---

### User Story 3 - Priority-Based Sorting (Priority: P1)

As a user viewing the task list, I want tasks automatically sorted by priority so that the most urgent tasks appear at the top.

**Why this priority**: Critical for workflow - ensures users always see their most important tasks first.

**Independent Test**: Can be tested by creating tasks with different priorities and verifying sort order.

**Acceptance Scenarios**:

1. **Given** tasks exist with P1, P2, P3, and P4 priorities, **When** viewing the task list, **Then** P1 tasks appear first, followed by P2, P3, then P4.
2. **Given** multiple tasks have the same priority, **When** viewing the task list, **Then** within same priority, tasks sort by due date (overdue first, then upcoming).
3. **Given** tasks have the same priority and no due dates, **When** viewing the task list, **Then** they sort by creation date (newest first).

---

### User Story 4 - Mobile Priority Selection (Priority: P2)

As a mobile user, I want the priority selector to be touch-friendly so that I can easily set priorities on my phone.

**Why this priority**: Important for mobile usability but not blocking core functionality.

**Independent Test**: Can be tested by using the priority selector on a mobile viewport (375px width).

**Acceptance Scenarios**:

1. **Given** a user is on a mobile device, **When** they tap the priority selector, **Then** all options have touch targets of at least 44x44 pixels.
2. **Given** a user is on a mobile device, **When** they select a priority, **Then** the selection registers correctly on first tap.

---

### User Story 5 - Priority with Due Dates Integration (Priority: P2)

As a user, I want priority sorting to work alongside due date sorting so that overdue P1 tasks appear before upcoming P1 tasks.

**Why this priority**: Enhances existing due date feature integration.

**Independent Test**: Can be tested by creating P1 tasks with different due dates and verifying combined sort order.

**Acceptance Scenarios**:

1. **Given** a P1 task is overdue and another P1 task is due tomorrow, **When** viewing the task list, **Then** the overdue P1 appears before the upcoming P1.
2. **Given** a P1 task due tomorrow and a P2 task overdue, **When** viewing the task list, **Then** the P1 task appears first (priority takes precedence over due date).

---

### Edge Cases

- What happens when a user changes priority on a completed task? → Priority updates normally, but completed tasks remain in their section.
- What happens if priority is null in existing tasks? → System treats null as P4 (default lowest priority).
- How does priority interact with the overdue red border? → Both visual indicators display (red border for overdue + priority badge).
- What if a user rapidly changes priority multiple times? → Only the final selection is saved; no intermediate states.

---

## Requirements

### Functional Requirements

- **FR-001**: System MUST allow users to set task priority (P1, P2, P3, or P4) when creating a new task.
- **FR-002**: System MUST allow users to change task priority when editing an existing task.
- **FR-003**: System MUST default new tasks to P4 priority if no priority is explicitly selected.
- **FR-004**: System MUST persist task priority across page refreshes and sessions.
- **FR-005**: System MUST display a colored flag/badge next to each task's title indicating its priority level.
- **FR-006**: System MUST use distinct colors for each priority level: red (P1), orange (P2), blue (P3), gray (P4).
- **FR-007**: System MUST sort task list by priority in ascending order (P1 first, then P2, P3, P4).
- **FR-008**: System MUST apply secondary sort by due date within same priority (overdue first, then upcoming, then null).
- **FR-009**: System MUST apply tertiary sort by creation date (newest first) when priority and due date are equal.
- **FR-010**: Priority selector MUST have touch targets of at least 44x44 pixels for mobile accessibility.
- **FR-011**: System MUST validate priority values (only 1, 2, 3, or 4 are accepted).
- **FR-012**: System MUST support clearing/resetting priority to default P4.
- **FR-013**: Priority changes MUST NOT affect other task properties (title, description, due date, completion status).
- **FR-014**: All existing task features (create, edit, delete, complete, due dates) MUST continue working unchanged.

### Key Entities

- **Task** (extended):
  - Priority: Numeric value 1-4 representing urgency (1=highest, 4=lowest)
  - Default value: 4 (lowest priority)
  - Indexed for efficient sorting queries

- **Priority Display**:
  - Text label: "P1", "P2", "P3", "P4"
  - Color mapping: P1→red, P2→orange, P3→blue, P4→gray
  - Visual element: Flag icon with colored background badge

---

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can set or change task priority in under 2 seconds (single tap/click selection).
- **SC-002**: Priority badges are visible and distinguishable within 500ms of page load.
- **SC-003**: Task list correctly sorts by priority within 1 second of any priority change.
- **SC-004**: 100% of existing tasks display with default P4 priority (backward compatibility).
- **SC-005**: Priority selector functions correctly on mobile viewports (375px width and above).
- **SC-006**: No regression in existing features - all current tests pass.
- **SC-007**: Users can identify priority levels at a glance without reading labels (color differentiation).
- **SC-008**: Task list loads with correct priority sort order on first render (no reordering flash).

---

## Scope

### In Scope

- Priority field (P1-P4) on Task entity
- Priority selector UI in task create/edit form
- Colored priority badges in task list
- Server-side sorting by priority → due date → created date
- Integration with existing due date feature
- Mobile-responsive priority selector
- Backward compatibility with existing tasks (null → P4)

### Out of Scope (Future Enhancements)

- Custom priority names or labels
- Priority-based notifications or reminders
- Drag-and-drop priority reordering
- Priority filtering (show only P1 tasks)
- Priority-based task grouping
- Keyboard shortcuts for priority assignment
- Bulk priority changes

---

## Assumptions

1. Users understand P1 = highest priority, P4 = lowest priority (industry standard).
2. Four priority levels are sufficient for most users (Todoist pattern).
3. Server-side sorting is acceptable (no client-side reordering needed).
4. Existing gray color scheme works for P4 (lowest) to indicate "low urgency".
5. Flag icon is universally understood as "priority" indicator.
6. SQLModel will auto-create the new column with default value.

---

## Dependencies

- Existing Task model and CRUD operations (from Feature 1)
- Existing due date feature and sorting logic (from Feature 2)
- Existing TaskForm and TaskItem components
- Tailwind CSS color utilities (red-500, orange-500, blue-500, gray-500)
