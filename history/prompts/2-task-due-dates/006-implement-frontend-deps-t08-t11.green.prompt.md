---
id: 006
title: Implement Frontend Dependencies T08-T11
stage: green
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.implement T08-T11
labels: ["implementation", "frontend", "dependencies", "types", "due-dates", "phase-3"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - frontend/package.json
  - frontend/lib/types.ts
  - specs/2-task-due-dates/tasks.md
tests:
  - T08: date-fns and react-datepicker dependencies added
  - T09: Task interface includes due_at field
  - T10: TaskCreateRequest includes optional due_at
  - T11: TaskUpdateRequest includes due_at with null support
---

## Prompt

/sp.implement T08-T11

Continuation from previous session - implementing Phase 3 Frontend Dependencies.

## Response snapshot

Successfully implemented Phase 3 Frontend Dependencies (T08-T11):

**T08 - Add Date Library Dependencies (frontend/package.json)**:
- Added `date-fns: ^3.6.0` for date formatting and comparisons
- Added `react-datepicker: ^6.9.0` for calendar UI component
- Added `@types/react-datepicker: ^6.2.0` for TypeScript support
- Note: Used `npm install --legacy-peer-deps` due to React 19 compatibility

**T09 - Add due_at to Task Interface (frontend/lib/types.ts)**:
- Added `due_at: string | null` to Task interface
- Field contains ISO 8601 timestamp or null
- Matches backend TaskResponse schema

**T10 - Add due_at to TaskCreateRequest (frontend/lib/types.ts)**:
- Added `due_at?: string` (optional)
- undefined = no due date set

**T11 - Add due_at to TaskUpdateRequest (frontend/lib/types.ts)**:
- Added `due_at?: string | null`
- undefined = don't change, null = clear, string = set new value
- Matches backend schema behavior for update semantics

**Dependencies installed**:
```json
{
  "date-fns": "^3.6.0",
  "react-datepicker": "^6.9.0",
  "@types/react-datepicker": "^6.2.0"
}
```

## Outcome

- Impact: Frontend TypeScript types aligned with backend schema, date libraries ready
- Tests: All 4 tasks acceptance criteria met
- Files: 2 frontend files modified, tasks.md updated
- Next prompts: /sp.implement T12-T13 for frontend utilities (dateUtils.ts)
- Reflection: React 19 peer dependency required --legacy-peer-deps flag

## Evaluation notes (flywheel)

- Failure modes observed: react-datepicker peer dependency conflict with React 19
- Resolution: Used --legacy-peer-deps flag (documented in tasks.md)
- Graders run and results (PASS/FAIL): TypeScript compilation PASS
- Prompt variant (if applicable): Session continuation, context restored from summary
- Next experiment (smallest change to try): Implement dateUtils.ts with formatDueDate function
