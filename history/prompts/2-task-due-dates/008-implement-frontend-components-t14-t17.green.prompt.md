---
id: 008
title: Implement Frontend Components T14-T17
stage: green
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.implement T14-T17
labels: ["implementation", "frontend", "components", "date-picker", "badge", "due-dates", "phase-5"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - frontend/components/DateTimePicker.tsx
  - frontend/components/DueDateBadge.tsx
  - frontend/components/TaskForm.tsx
  - frontend/components/TaskItem.tsx
  - specs/2-task-due-dates/tasks.md
tests:
  - T14: DateTimePicker with calendar, time selection, clear button
  - T15: DueDateBadge with color-coded relative time display
  - T16: TaskForm integrates DateTimePicker with due_at state
  - T17: TaskItem displays DueDateBadge for tasks with due dates
---

## Prompt

/sp.implement T14-T17

## Response snapshot

Successfully implemented Phase 5 Frontend Components (T14-T17):

**T14 - DateTimePicker Component (frontend/components/DateTimePicker.tsx)**:
- Created wrapper around react-datepicker
- 15-minute time intervals
- isClearable for removing dates
- Mobile portal mode (detects viewport < 640px)
- minDate set to today for new tasks
- Uses input-field class for consistent styling

**T15 - DueDateBadge Component (frontend/components/DueDateBadge.tsx)**:
- Uses formatDueDate utility for relative time
- Color-coded badge with clock icon:
  - Red (text-red-600, bg-red-50): Overdue
  - Amber (text-amber-600, bg-amber-50): Today
  - Blue (text-blue-600, bg-blue-50): Tomorrow
  - Gray (text-gray-500): Future
- Returns null when no due date (graceful hiding)

**T16 - TaskForm Integration (frontend/components/TaskForm.tsx)**:
- Added DateTimePicker import
- Added dueAt state with Date | null
- Pre-fills from task.due_at in edit mode
- Converts to ISO string on submit
- Handles null for clearing in edit mode

**T17 - TaskItem Integration (frontend/components/TaskItem.tsx)**:
- Added DueDateBadge import
- Badge renders below description
- Positioned alongside "Created" timestamp
- Badge auto-hides when no due_at

## Outcome

- Impact: Full due date UI - users can set, view, and manage due dates
- Tests: All 4 tasks acceptance criteria met
- Files: 2 new components, 2 existing components modified
- Next prompts: /sp.implement T18-T19 for styling polish
- Reflection: Component composition pattern works well for date features

## Evaluation notes (flywheel)

- Failure modes observed: None - clean component implementation
- Graders run and results (PASS/FAIL): TypeScript compilation PASS
- Prompt variant (if applicable): Standard task range
- Next experiment (smallest change to try): Add overdue visual distinction (red border)
