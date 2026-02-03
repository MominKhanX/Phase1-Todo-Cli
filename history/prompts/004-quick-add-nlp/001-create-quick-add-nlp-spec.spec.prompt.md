---
id: 001
title: Create Quick Add NLP Spec
stage: spec
date: 2026-02-03
surface: agent
model: claude-opus-4-5-20251101
feature: 004-quick-add-nlp
branch: 004-quick-add-nlp
user: user
command: /sp.specify
labels: ["spec", "quick-add", "natural-language", "parsing", "todoist"]
links:
  spec: specs/004-quick-add-nlp/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-quick-add-nlp/spec.md
  - specs/004-quick-add-nlp/checklists/requirements.md
tests:
  - Specification has all mandatory sections
  - No NEEDS CLARIFICATION markers
  - Requirements are testable
  - Success criteria are measurable
---

## Prompt

/sp.specify Add Quick Add Bar & Natural Language Parsing – Todoist-Level Feature

Project: Enhance the todo web app with a floating quick-add input bar and natural language parsing, directly competing with Todoist's core magic.

Target audience: Power-users and judges who value speed and intelligence.

Focus: Add floating bottom/top bar for quick task entry, parse text like "Buy milk tomorrow #shopping p1" → auto-set title, due_at, priority, tags.

Success criteria:
- Floating input bar always visible (bottom or top)
- Parse natural language: due date (tomorrow, next week, 3pm), priority (p1/p2), tags (#work #urgent)
- Create task instantly on Enter
- Integrate with existing backend (create endpoint)
- Show success toast or inline feedback
- Responsive: Works on mobile (keyboard-friendly)
- No breaking changes to current UI/CRUD
- Code generated from specs

## Response snapshot

Successfully created feature specification for Quick Add Bar with Natural Language Parsing:

**Branch**: `004-quick-add-nlp`
**Spec File**: `specs/004-quick-add-nlp/spec.md`

**User Stories** (6 total):
- P1: Quick Task Entry - Basic quick add functionality
- P1: Natural Language Date Parsing - Tomorrow, next week, 3pm, etc.
- P1: Priority Parsing - p1/p2/p3/p4 extraction
- P2: Tag Extraction - #hashtag parsing
- P1: Combined Parsing - Full natural language input
- P2: Mobile-Friendly Quick Add

**Functional Requirements** (14 total):
- FR-001 to FR-014 covering input bar, parsing, defaults, feedback, integration

**Success Criteria** (8 total):
- SC-001 to SC-008 with measurable metrics

**Key Decisions**:
- Tags stored even if filtering not yet supported
- Parsing is best-effort with graceful fallbacks
- Position at bottom of viewport
- No confirmation before task creation (speed priority)

**Checklist Status**: PASSED - All 16 validation items complete

## Outcome

- Impact: Complete specification ready for implementation planning
- Tests: All checklist items passed
- Files: 2 files created (spec.md, requirements.md checklist)
- Next prompts: `/sp.plan` to create implementation plan
- Reflection: User requirements were detailed; minimal interpretation needed

## Evaluation notes (flywheel)

- Failure modes observed: None - user input was comprehensive
- Graders run and results (PASS/FAIL): Spec quality checklist PASS
- Prompt variant (if applicable): Standard spec generation from detailed user input
- Next experiment: Implementation planning for parsing utilities and components
