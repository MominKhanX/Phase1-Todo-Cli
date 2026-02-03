---
id: 001
title: Create Task Priorities Spec
stage: spec
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 3-task-priorities
branch: 3-task-priorities
user: user
command: /sp.specify
labels: ["specification", "priorities", "p1-p4", "flags", "sorting", "todoist"]
links:
  spec: specs/3-task-priorities/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/3-task-priorities/spec.md
  - specs/3-task-priorities/checklists/requirements.md
tests:
  - Spec quality checklist: All items passed
---

## Prompt

/sp.specify Add Priorities (P1–P4) with Colored Flags & Sorting – Todoist-Level Feature

Project: Enhance the existing todo web app with professional priority levels that add visual urgency and hierarchy, directly competing with Todoist.

Target audience: Productivity power-users and hackathon judges who value visual clarity, quick scanning, and extensibility.

Focus: Add a priority field (P1 high → P4 low) to tasks, show colored flags/badges in UI, sort list by priority then due date, integrate seamlessly with existing CRUD and due dates.

Success criteria:
- Users can set priority (P1–P4) when creating/editing a task
- Priority selector is simple dropdown or 4 icon buttons
- In task list: Show colored flag/badge next to title (red P1, orange P2, blue P3, gray P4)
- Sort tasks: P1 first, then P2, P3, P4, then by due_at, then created_at DESC
- Backend persists priority as integer (1–4, nullable default 4)
- All existing features continue working
- Responsive: Selector works on mobile

## Response snapshot

Successfully created feature specification for Task Priorities (P1-P4):

**Branch**: `3-task-priorities`
**Spec**: `specs/3-task-priorities/spec.md`

**User Stories (5)**:
1. Set Task Priority (P1) - Core priority assignment
2. View Priority Badge (P1) - Colored flag display
3. Priority-Based Sorting (P1) - Automatic list ordering
4. Mobile Priority Selection (P2) - Touch-friendly selector
5. Due Dates Integration (P2) - Combined sorting logic

**Functional Requirements (14)**:
- FR-001 to FR-004: Priority CRUD operations
- FR-005 to FR-006: Visual badge display
- FR-007 to FR-009: Three-level sorting logic
- FR-010 to FR-014: UX and compatibility

**Color Scheme**:
- P1: Red (text-red-500) - Highest urgency
- P2: Orange (text-orange-500)
- P3: Blue (text-blue-500)
- P4: Gray (text-gray-500) - Default, lowest

**Success Criteria (8)**:
- Sub-2-second priority selection
- Correct sort order on page load
- Mobile viewport support (375px+)
- 100% backward compatibility

## Outcome

- Impact: Complete specification ready for implementation planning
- Quality: All 16 checklist items passed
- No clarifications needed: User provided comprehensive requirements
- Next prompts: /sp.plan to create implementation design

## Evaluation notes (flywheel)

- Failure modes observed: None - comprehensive user input
- Graders run and results: Spec quality checklist PASS
- Prompt variant: Detailed feature description with explicit requirements
- Next experiment: Run /sp.plan to design implementation
