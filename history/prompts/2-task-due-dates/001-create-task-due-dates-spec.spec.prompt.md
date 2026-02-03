---
id: 001
title: Create Task Due Dates Specification
stage: spec
date: 2026-01-15
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.specify
labels: ["specification", "due-dates", "relative-time", "todoist-feature", "phase-3"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/2-task-due-dates/spec.md
  - specs/2-task-due-dates/checklists/requirements.md
tests:
  - Checklist validation PASSED (16/16 items)
---

## Prompt

/sp.specify Add Due Dates & Relative Time Display to Tasks – Todoist-Level Feature

Project: Enhance the existing todo web app with professional due date functionality that makes tasks feel actionable, urgent, and visually clear, directly competing with Todoist.

Target audience: Productivity power-users and hackathon judges who value real-world usability, visual clarity, and extensibility.

Focus: Add due date/time selection to tasks, display smart relative time in the UI (e.g., "Today", "Tomorrow", "In 3 days", "Overdue – red"), and integrate seamlessly with existing CRUD flows.

Success criteria:
- Users can set optional due date/time when creating/editing a task
- Due date picker is modern, calendar-based, with time selector
- In task list: Show relative time with color coding
- Sort tasks by due date (upcoming first, overdue at top)
- Backend persists due_at as timestamp (nullable)
- All existing features continue working
- Responsive: Picker works perfectly on mobile
- No breaking changes to current UI/UX

## Response snapshot

Successfully created comprehensive specification for Task Due Dates feature:

**Branch**: `2-task-due-dates`
**Spec File**: `specs/2-task-due-dates/spec.md`

**User Stories** (6 total):
- P1: Set Due Date on New Task
- P1: View Relative Time Display
- P1: Edit Due Date on Existing Task
- P2: Automatic Task Sorting by Urgency
- P2: Mobile-Friendly Date Selection
- P2: Visual Distinction for Overdue Tasks

**Functional Requirements** (20 total):
- Data & Storage: 4 requirements
- Task Creation & Editing: 5 requirements
- Display & Visualization: 4 requirements
- Sorting & Organization: 3 requirements
- Responsiveness: 2 requirements
- Backward Compatibility: 2 requirements

**Success Criteria** (8 measurable outcomes):
- 3 taps to set due date
- 1 second to identify overdue tasks
- 100% existing functionality preserved
- Full mobile compatibility

**Checklist**: All 16 quality items PASSED

## Outcome

- Impact: Complete specification ready for implementation planning
- Tests: Quality checklist 16/16 passed
- Files: 2 files created (spec.md, requirements.md checklist)
- Next prompts: /sp.plan to create implementation plan
- Reflection: User provided detailed requirements enabling complete spec without clarifications

## Evaluation notes (flywheel)

- Failure modes observed: None - user input was comprehensive
- Graders run and results (PASS/FAIL): Checklist validation PASS
- Prompt variant (if applicable): Full feature description provided
- Next experiment (smallest change to try): Run /sp.plan to generate architecture
