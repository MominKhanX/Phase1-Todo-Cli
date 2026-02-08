---
id: 003
title: Generate Due Dates Tasks
stage: tasks
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.tasks
labels: ["tasks", "task-generation", "due-dates", "implementation-ready"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/2-task-due-dates/tasks.md
tests:
  - 27 tasks generated across 7 phases
  - All tasks atomic and implementable
  - Dependencies correctly mapped
---

## Prompt

/sp.tasks

Generate a detailed tasks.md file from the plan in specs/2-task-due-dates/plan.md for implementing "Add Due Dates & Relative Time Display to Tasks".

Goal: Create a clean, prioritized, granular task list that Claude can implement one-by-one or in small batches with /sp.implement.

Structure each task as:
- Task ID: Txx (e.g., T01, T02...)
- Title: Short, descriptive name
- Priority: P1 (critical), P2 (important), P3 (nice-to-have)
- Effort: Low / Medium / High
- Description: 3–5 bullet points of exactly what to do
- Affected Files: List of files to create/modify (with path)
- Dependencies: Previous task IDs this depends on
- Test Steps: 2–3 manual test cases to verify
- Acceptance Criteria: Measurable outcome

Group tasks into the 7 phases from the plan:
1. Backend Schema Updates
2. Backend Route Updates
3. Frontend Dependencies
4. Frontend Utilities
5. Frontend Components
6. Styling & Polish
7. Integration Testing

Prioritize:
- P1: Core functionality (schema, endpoints, form, display)
- P2: UX polish (colors, sorting, mobile)
- P3: Edge cases & testing

Ensure:
- All tasks are atomic (small enough for one /sp.implement call)
- No breaking changes to existing code
- Use existing patterns (useTasks hook, Tailwind classes)
- Include migration note for Neon DB (auto-create or manual ALTER TABLE)
- Reference date-fns and react-datepicker for date handling

Output: A clean tasks.md file in specs/2-task-due-dates/tasks.md, ready for /sp.implement.

## Response snapshot

Successfully generated comprehensive tasks.md with 27 tasks across 7 phases:

**Phase 1 - Backend Schema Updates (T01-T04)**: P1, Low effort
- T01: Add due_at field to Task model
- T02: Add due_at to TaskCreateRequest
- T03: Add due_at to TaskUpdateRequest
- T04: Add due_at to TaskResponse

**Phase 2 - Backend Route Updates (T05-T07)**: P1, Medium effort
- T05: Update create_task to accept due_at
- T06: Update update_task to handle due_at
- T07: Update list_tasks with urgency sorting

**Phase 3 - Frontend Dependencies (T08-T11)**: P1, Low effort
- T08: Add date-fns and react-datepicker
- T09-T11: Update TypeScript interfaces

**Phase 4 - Frontend Utilities (T12-T13)**: P1, Low effort
- T12: Create formatDueDate function
- T13: Export DueDateDisplay interface

**Phase 5 - Frontend Components (T14-T17)**: P1, Medium effort
- T14: Create DateTimePicker component
- T15: Create DueDateBadge component
- T16: Add DateTimePicker to TaskForm
- T17: Add DueDateBadge to TaskItem

**Phase 6 - Styling & Polish (T18-T19)**: P2, Low effort
- T18: Add visual distinction for overdue tasks
- T19: Add react-datepicker CSS overrides

**Phase 7 - Integration Testing (T20-T27)**: P3, Low effort
- 8 manual test scenarios covering all functionality

Each task includes: description, affected files, dependencies, test steps, and acceptance criteria.

## Outcome

- Impact: Complete task breakdown ready for /sp.implement execution
- Tests: 27 tasks with individual acceptance criteria
- Files: 1 file created (tasks.md)
- Next prompts: /sp.implement T01-T04 to begin backend implementation
- Reflection: Tasks are atomic and follow existing codebase patterns

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Task structure validation PASS
- Prompt variant (if applicable): Detailed user prompt with exact structure requirements
- Next experiment (smallest change to try): Execute T01-T04 backend schema tasks
