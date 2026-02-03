---
id: 002
title: Create Due Dates Implementation Plan
stage: plan
date: 2026-01-15
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.plan
labels: ["planning", "architecture", "due-dates", "backend", "frontend", "phase-planning"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/2-task-due-dates/research.md
  - specs/2-task-due-dates/data-model.md
  - specs/2-task-due-dates/contracts/openapi-updates.yaml
  - specs/2-task-due-dates/quickstart.md
  - specs/2-task-due-dates/plan.md
tests:
  - Constitution Check: 7/7 principles validated PASS
  - Research phase complete with all decisions documented
  - Data model extends existing Task entity (backward compatible)
---

## Prompt

/sp.plan

Plan the implementation of "Add Due Dates & Relative Time Display to Tasks" from the spec in specs/2-task-due-dates/spec.md.

Target: Produce a clear, phased, high-quality implementation architecture that respects all success criteria, constraints, and deliverables.

Key Principles:
- Minimal disruption: Extend existing models, schemas, hooks, components without breaking current CRUD flows
- Clean separation: Backend changes (schema + endpoints) first, then frontend (form + display + sorting)
- Progressive enhancement: Feature is optional (due_at nullable), no required fields
- Performance & UX: Efficient sorting, real-time relative time, mobile-first picker
- Safety: Handle UTC timestamps, edge cases (no due date, past dates, invalid inputs)
- Testing focus: Include manual test steps for each phase

Structure the plan in these sections:
1. Overall Architecture Overview (high-level flow, affected files)
2. Backend Implementation Phases (schema, schemas.py, routes/tasks.py, database migration note)
3. Frontend Implementation Phases (TaskForm, TaskItem, TaskList, useTasks hook, date-fns integration)
4. Integration & Sorting Logic
5. UX & Visual Design Guidelines (colors, badges, mobile behavior)
6. Edge Cases & Error Handling
7. Testing Plan (manual steps to verify)
8. Deployment & Migration Notes (Neon DB auto-create or manual)

Prioritize P1 user stories first (set/view/edit due date, relative time display).
Estimate effort per phase (low/medium/high).
Ensure all code is generated via /sp.implement — no manual edits.

Output a clear, numbered plan ready for /sp.tasks to break into actionable tasks.

## Response snapshot

Successfully created comprehensive implementation plan for Task Due Dates feature:

**Phase 0 - Research (research.md)**:
- Selected react-datepicker for calendar/time selection
- Selected date-fns for relative time formatting (tree-shakeable, ~3KB)
- Server-side sorting with PostgreSQL ORDER BY
- UTC storage, browser-side timezone conversion

**Phase 1 - Design Artifacts**:
- data-model.md: Extended Task entity with due_at: Optional[datetime]
- openapi-updates.yaml: API contract changes for all task endpoints
- quickstart.md: Step-by-step implementation guide

**Implementation Plan (plan.md)** - 7 Phases, 27 Tasks:
1. Backend Schema Updates (T01-T04) - Low effort
2. Backend Route Updates (T05-T07) - Medium effort
3. Frontend Dependencies (T08-T11) - Low effort
4. Frontend Utilities (T12-T13) - Low effort
5. Frontend Components (T14-T17) - Medium effort
6. Styling & Polish (T18-T19) - Low effort
7. Integration Testing (T20-T27) - Low effort

**Key Technical Decisions**:
- Sort order: Overdue → Upcoming by date → Undated
- Color coding: Red (overdue), Amber (today), Blue (tomorrow), Gray (future)
- Mobile: Portal mode for date picker (bottom sheet)
- No breaking changes to existing API

## Outcome

- Impact: Complete implementation architecture ready for /sp.tasks
- Tests: Constitution Check 7/7 PASS, all design decisions documented
- Files: 5 planning artifacts created
- Next prompts: /sp.tasks to generate actionable task list
- Reflection: Existing codebase patterns enabled straightforward extension

## Evaluation notes (flywheel)

- Failure modes observed: PowerShell unavailable (worked around with bash)
- Graders run and results (PASS/FAIL): Constitution compliance PASS
- Prompt variant (if applicable): User-provided detailed 8-section structure
- Next experiment (smallest change to try): Generate tasks.md and begin implementation
