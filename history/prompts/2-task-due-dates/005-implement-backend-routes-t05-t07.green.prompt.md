---
id: 005
title: Implement Backend Routes T05-T07
stage: green
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.implement T05-T07
labels: ["implementation", "backend", "routes", "due-dates", "sorting", "phase-2"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - backend/routes/tasks.py
  - specs/2-task-due-dates/tasks.md
tests:
  - T05: create_task accepts due_at field
  - T06: update_task handles due_at (set, clear, preserve)
  - T07: list_tasks sorts by urgency (overdue → upcoming → undated)
---

## Prompt

/sp.implement T05-T07

## Response snapshot

Successfully implemented Phase 2 Backend Route Updates (T05-T07):

**T05 - create_task() (backend/routes/tasks.py)**:
- Added `due_at=request.due_at` to Task constructor
- Tasks created with due_at when provided, null when omitted

**T06 - update_task() (backend/routes/tasks.py)**:
- Added check for `"due_at" in request.model_fields_set`
- Distinguishes between null (clear) and omitted (preserve)
- Sets `task.due_at = request.due_at` when field is explicitly provided

**T07 - list_tasks() (backend/routes/tasks.py)**:
- Added `from sqlalchemy import case, func` import
- Updated sort order with urgency-based sorting:
  ```python
  query.order_by(
      case((Task.due_at.isnot(None) & (Task.due_at < func.now()), 0), else_=1),
      Task.due_at.asc().nullslast(),
      Task.created_at.desc()
  )
  ```
- Updated docstring and endpoint description

**Sort Order Logic**:
1. Overdue tasks (due_at < now) - value 0, sorted first
2. Upcoming tasks (due_at >= now) - value 1, by due_at ascending
3. Tasks without due date - nulls last, by created_at descending

## Outcome

- Impact: Backend API fully supports due dates (create, update, list with sorting)
- Tests: All 3 tasks acceptance criteria met
- Files: 1 backend file modified, tasks.md updated
- Next prompts: /sp.implement T08-T11 for frontend dependencies and types
- Reflection: Using model_fields_set enables proper null vs omitted distinction

## Evaluation notes (flywheel)

- Failure modes observed: None - clean route updates
- Graders run and results (PASS/FAIL): Route implementation PASS
- Prompt variant (if applicable): Minimal prompt, context from tasks.md
- Next experiment (smallest change to try): Implement frontend dependencies T08-T11
