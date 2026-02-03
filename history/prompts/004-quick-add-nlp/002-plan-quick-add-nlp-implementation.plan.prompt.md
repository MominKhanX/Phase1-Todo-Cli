---
id: 002
title: Plan Quick Add NLP Implementation
stage: plan
date: 2026-02-03
surface: agent
model: claude-opus-4-5-20251101
feature: 004-quick-add-nlp
branch: 004-quick-add-nlp
user: user
command: /sp.plan
labels: ["plan", "quick-add", "natural-language", "parsing", "architecture", "frontend"]
links:
  spec: specs/004-quick-add-nlp/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-quick-add-nlp/plan.md
tests:
  - Plan covers all functional requirements
  - Architecture diagram provided
  - Parsing logic specified with examples
  - Testing plan included
---

## Prompt

/sp.plan

Plan the implementation of "Add Quick Add Bar & Natural Language Parsing" from the spec.

Key constraints provided:
- Minimal disruption (reuse existing create_task endpoint)
- Frontend-only feature (no backend changes)
- Progressive enhancement (basic task creation if parsing fails)
- Phases: P1 core functionality, P2 advanced parsing, P3 edge cases

Structure the plan in these sections:
1. Overall Architecture Overview
2. Frontend Implementation Phases
3. Parsing Logic Details
4. UX & Visual Design Guidelines
5. Edge Cases & Error Handling
6. Testing Plan
7. Deployment & Notes

## Response snapshot

Successfully created comprehensive implementation plan for Quick Add Bar with Natural Language Parsing:

**Plan File**: `specs/004-quick-add-nlp/plan.md`

**Architecture Overview**:
- QuickAddBar component (fixed bottom positioning)
- parseQuickAdd() utility for NLP parsing
- Integration with existing tasksApi.create()
- Toast notifications for feedback

**Implementation Phases** (4 total):
- Phase 1: Core Quick Add Bar UI (P1) - Basic floating input bar
- Phase 2: Natural Language Parsing Utilities (P1) - parsePriority, parseTags, parseDate
- Phase 3: Parser Integration (P1) - Connect parsing to component
- Phase 4: Polish & Edge Cases (P2) - Mobile support, error handling

**Parsing Logic**:
- Priority: Regex `/\b[pP]([1-4])\b/` for p1-p4
- Tags: Regex `/#([\w-]+)/g` for #hashtags
- Dates: Pattern matching with date-fns for "tomorrow", "next week", "in X days", etc.

**Key Design Decisions**:
- Frontend-only parsing (no backend changes)
- Tags stored in description as JSON
- Fixed bottom positioning (mobile-friendly)
- No confirmation dialog (speed priority)

**Files to Create**:
- frontend/lib/quickAddParser.ts
- frontend/components/QuickAddBar.tsx

**Files to Modify**:
- frontend/app/dashboard/page.tsx
- frontend/lib/types.ts (optional)

## Outcome

- Impact: Complete implementation plan ready for task generation
- Tests: Plan includes unit tests and manual test cases
- Files: 1 file created (plan.md with 400+ lines)
- Next prompts: `/sp.tasks` to generate implementation tasks
- Reflection: Existing patterns (Toast, dateUtils) informed the design; no new dependencies needed

## Evaluation notes (flywheel)

- Failure modes observed: None - spec was comprehensive with clear requirements
- Graders run and results (PASS/FAIL): Plan completeness check PASS
- Prompt variant (if applicable): Standard plan generation with detailed structure requirements
- Next experiment: Task generation to break plan into atomic implementation steps
