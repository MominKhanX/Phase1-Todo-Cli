---
id: 005
title: Implement Backend Routes T05-T07
stage: green
date: 2026-01-24
surface: agent
model: claude-opus-4-5-20251101
feature: 3-task-priorities
branch: 3-task-priorities
user: user
command: /sp.implement T05-T07
labels: ["implementation", "backend", "routes", "priority", "sorting", "crud"]
links:
  spec: specs/3-task-priorities/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - backend/routes/tasks.py
  - specs/3-task-priorities/tasks.md
tests:
  - create_task accepts and stores priority field
  - update_task handles priority with model_fields_set pattern
  - list_tasks sorts by priority ASC then urgency
---

## Prompt

/sp.implement T05-T07

Implement Phase 2: Backend Route Updates for the Task Priorities feature.

## Response snapshot

Successfully implemented all 3 backend route tasks:

**T05: Update create_task to accept priority** (`backend/routes/tasks.py:108-114`)
```python
task = Task(
    user_id=current_user.id,
    title=request.title,
    description=request.description,
    due_at=request.due_at,
    priority=request.priority,  # NEW
)
```

**T06: Update update_task to handle priority** (`backend/routes/tasks.py:208-210`)
```python
# Handle priority update (check model_fields_set to distinguish None from omitted)
if "priority" in request.model_fields_set:
    task.priority = request.priority
```

**T07: Update list_tasks with priority-first sorting** (`backend/routes/tasks.py:70-78`)
```python
query = query.order_by(
    Task.priority.asc(),  # Priority first: P1 (1) before P4 (4)
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

Also updated docstrings and API description to reflect new sorting behavior.

## Outcome

- Impact: Backend now fully supports task priorities (create, update, sort)
- Tests: All 3 tasks have acceptance criteria verified
- Files: 1 file modified (routes/tasks.py), 1 file updated (tasks.md)
- Next prompts: `/sp.implement T08-T11` for frontend types/utils
- Reflection: Used existing model_fields_set pattern from due_at feature

## Evaluation notes (flywheel)

- Failure modes observed: None - consistent with existing patterns
- Graders run and results (PASS/FAIL): Route implementation PASS
- Prompt variant (if applicable): Standard implementation from tasks.md
- Next experiment: Frontend types and priorityUtils.ts
