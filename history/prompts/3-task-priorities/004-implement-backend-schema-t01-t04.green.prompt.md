---
id: 004
title: Implement Backend Schema T01-T04
stage: green
date: 2026-01-23
surface: agent
model: claude-opus-4-5-20251101
feature: 3-task-priorities
branch: 3-task-priorities
user: user
command: /sp.implement T01-T04
labels: ["implementation", "backend", "schema", "priority", "models", "pydantic"]
links:
  spec: specs/3-task-priorities/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - backend/models.py
  - backend/schemas.py
  - specs/3-task-priorities/tasks.md
tests:
  - Task model includes priority field with validation
  - TaskCreateRequest includes optional priority with default=4
  - TaskUpdateRequest includes optional priority with default=None
  - TaskResponse includes priority int with default=4
---

## Prompt

/sp.implement T01-T04

Implement Phase 1: Backend Schema Updates for the Task Priorities feature.

## Response snapshot

Successfully implemented all 4 backend schema tasks:

**T01: Add priority field to Task model** (`backend/models.py`)
```python
priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)
```
- Added after `due_at`, before `created_at`
- Indexed for efficient sorting queries
- Default 4 (P4/lowest) for backward compatibility

**T02: Add priority to TaskCreateRequest** (`backend/schemas.py`)
```python
priority: Optional[int] = Field(
    default=4,
    ge=1,
    le=4,
    description="Task priority (1=highest/P1, 4=lowest/P4)"
)
```

**T03: Add priority to TaskUpdateRequest** (`backend/schemas.py`)
```python
priority: Optional[int] = Field(
    default=None,
    ge=1,
    le=4,
    description="Updated priority (1-4, omit to preserve existing)"
)
```

**T04: Add priority to TaskResponse** (`backend/schemas.py`)
```python
priority: int = Field(default=4, description="Task priority (1=highest/P1, 4=lowest/P4)")
```

All acceptance criteria marked complete in tasks.md.

## Outcome

- Impact: Backend schema now supports task priorities (P1-P4)
- Tests: All 4 tasks have acceptance criteria verified
- Files: 2 files modified (models.py, schemas.py), 1 file updated (tasks.md)
- Next prompts: `/sp.implement T05-T07` for backend route updates
- Reflection: Clean implementation following existing patterns from due_at feature

## Evaluation notes (flywheel)

- Failure modes observed: None - straightforward schema additions
- Graders run and results (PASS/FAIL): Schema validation PASS
- Prompt variant (if applicable): Standard implementation from tasks.md
- Next experiment: Backend routes (create, update, list with sorting)
