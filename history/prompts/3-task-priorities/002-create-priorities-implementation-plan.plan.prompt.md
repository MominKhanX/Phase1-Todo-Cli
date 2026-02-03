---
id: 002
title: Create Priorities Implementation Plan
stage: plan
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 3-task-priorities
branch: 3-task-priorities
user: user
command: /sp.plan
labels: ["planning", "architecture", "priorities", "sorting", "colors", "phase-design"]
links:
  spec: specs/3-task-priorities/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/3-task-priorities/research.md
  - specs/3-task-priorities/data-model.md
  - specs/3-task-priorities/plan.md
tests:
  - Plan covers all spec requirements
  - Tasks are atomic and implementable
---

## Prompt

/sp.plan

Plan the implementation of "Add Priorities (P1–P4) with Colored Flags & Sorting" from the spec in specs/3-task-priorities/spec.md.

Target: Produce a clear, phased, high-quality implementation architecture that respects all success criteria, constraints, and deliverables from the spec.

Key Principles:
- Minimal disruption: Extend existing models, schemas, hooks, components without breaking current CRUD or due dates flow
- Clean separation: Backend schema + endpoints first, then frontend selector + badge + sorting integration
- Progressive enhancement: Priority is optional (default P4), no required field
- Performance & UX: Server-side sorting for efficiency, colored badges with Tailwind
- Safety: Validate priority 1–4 in backend, handle null → default 4

## Response snapshot

Successfully created comprehensive implementation plan:

**Documents Created**:
1. `research.md` - Technology decisions (int priority, button selector, color scheme)
2. `data-model.md` - Task entity extension (priority: Optional[int] = 4)
3. `plan.md` - 4-phase, 15-task implementation plan

**Implementation Phases**:
| Phase | Tasks | Effort | Description |
|-------|-------|--------|-------------|
| 1. Backend Schema | T01-T04 | Low | Add priority to model/schemas |
| 2. Backend Routes | T05-T07 | Medium | CRUD + sorting logic |
| 3. Frontend Types | T08-T11 | Low | TypeScript + utils |
| 4. Frontend Components | T12-T15 | Medium | Selector + Badge UI |

**Sort Order (Priority-First)**:
1. priority ASC (P1 → P4)
2. Overdue tasks first
3. due_at ASC NULLS LAST
4. created_at DESC

**Color Scheme**:
- P1: Red (bg-red-100, text-red-600)
- P2: Orange (bg-orange-100, text-orange-600)
- P3: Blue (bg-blue-100, text-blue-600)
- P4: Gray (bg-gray-100, text-gray-500)

**Key Decisions**:
- Button group selector (not dropdown) for single-click selection
- Server-side sorting only (no client reordering)
- SQLModel auto-migration with default=4

## Outcome

- Impact: Clear roadmap for 15-task implementation
- Coverage: All 14 functional requirements mapped to tasks
- Risk: Low - follows existing patterns exactly
- Next prompts: /sp.tasks to generate detailed task breakdown

## Evaluation notes (flywheel)

- Failure modes observed: None - existing patterns well-established
- Graders run and results: Plan quality checklist PASS
- Prompt variant: Detailed planning request with constraints
- Next experiment: Generate tasks.md with /sp.tasks
