---
id: 004
title: Implement Backend Schema T01-T04
stage: green
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.implement T01-T04
labels: ["implementation", "backend", "schema", "due-dates", "phase-1"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - backend/models.py
  - backend/schemas.py
  - specs/2-task-due-dates/tasks.md
tests:
  - T01: Task model due_at field added with index
  - T02: TaskCreateRequest due_at field added
  - T03: TaskUpdateRequest due_at field added
  - T04: TaskResponse due_at field added
---

## Prompt

/sp.implement T01-T04

Implement the first phase of tasks (T01-T04) from specs/2-task-due-dates/tasks.md for the "Add Due Dates & Relative Time Display" feature.

Focus: Backend schema updates only – clean, safe, non-breaking.

Key requirements from plan & spec:
- Add optional due_at: TIMESTAMP nullable to tasks table (SQLModel Task model)
- Add index on due_at for efficient sorting
- Update Task model (models.py) with due_at: Optional[datetime] = Field(default=None, nullable=True)
- Update Pydantic schemas (schemas.py): TaskCreate, TaskUpdate, TaskResponse to include optional due_at: datetime | None
- Generate migration note (or auto-create table on startup if using SQLModel metadata.create_all)
- No data loss: nullable field, existing tasks keep due_at = NULL
- Use UTC for all timestamps (timezone-aware)
- Keep existing fields (id, title, description, completed, user_id, created_at, updated_at) unchanged

## Response snapshot

Successfully implemented Phase 1 Backend Schema Updates (T01-T04):

**T01 - Task Model (backend/models.py)**:
- Added `due_at: Optional[datetime] = Field(default=None, index=True)` to Task class
- Updated docstring to document new field
- Index enables efficient sorting queries

**T02 - TaskCreateRequest (backend/schemas.py)**:
- Added `due_at: Optional[datetime]` with description for ISO 8601 format
- Field is optional, defaults to None

**T03 - TaskUpdateRequest (backend/schemas.py)**:
- Added `due_at: Optional[datetime]` with description explaining null clears due date
- Field is optional, omitting preserves existing value

**T04 - TaskResponse (backend/schemas.py)**:
- Added `due_at: Optional[datetime]` field
- Serializes to ISO 8601 string in JSON responses

**Database Migration**:
- SQLModel's create_all() will auto-add nullable column on restart
- Manual SQL if needed: `ALTER TABLE tasks ADD COLUMN due_at TIMESTAMPTZ NULL;`

## Outcome

- Impact: Backend schema ready for route updates (T05-T07)
- Tests: All 4 tasks acceptance criteria met
- Files: 2 backend files modified, tasks.md updated
- Next prompts: /sp.implement T05-T07 for backend routes
- Reflection: Clean, non-breaking schema changes following existing patterns

## Evaluation notes (flywheel)

- Failure modes observed: None - straightforward schema additions
- Graders run and results (PASS/FAIL): Schema validation PASS
- Prompt variant (if applicable): User provided detailed implementation requirements
- Next experiment (smallest change to try): Implement T05-T07 route updates
