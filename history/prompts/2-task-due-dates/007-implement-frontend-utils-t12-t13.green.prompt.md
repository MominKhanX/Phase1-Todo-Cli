---
id: 007
title: Implement Frontend Utilities T12-T13
stage: green
date: 2026-01-16
surface: agent
model: claude-opus-4-5-20251101
feature: 2-task-due-dates
branch: 2-task-due-dates
user: user
command: /sp.implement T12-T13
labels: ["implementation", "frontend", "utilities", "date-formatting", "due-dates", "phase-4"]
links:
  spec: specs/2-task-due-dates/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - frontend/lib/dateUtils.ts
  - specs/2-task-due-dates/tasks.md
tests:
  - T12: formatDueDate returns correct text for overdue, today, tomorrow, future
  - T13: DueDateDisplay interface exported and importable
---

## Prompt

/sp.implement T12-T13

## Response snapshot

Successfully implemented Phase 4 Frontend Utilities (T12-T13):

**T12 - Create Date Utility Functions (frontend/lib/dateUtils.ts)**:
- Created new file with formatDueDate() function
- Uses date-fns: format, isToday, isTomorrow, isPast, differenceInDays, differenceInHours
- Handles all date scenarios:
  - Overdue: red styling (text-red-600, bg-red-50), "Overdue X days/hours"
  - Today: amber styling (text-amber-600, bg-amber-50), "Today at HH:MM"
  - Tomorrow: blue styling (text-blue-600, bg-blue-50), "Tomorrow at HH:MM"
  - Future (<=30 days): gray styling (text-gray-500), "In X days"
  - Far future (>30 days): gray styling, "MMM d" format
  - Null: returns null (no error)

**T13 - Export DueDateDisplay Interface (frontend/lib/dateUtils.ts)**:
- Interface exported with JSDoc documentation
- Properties: text, colorClass, bgClass, isOverdue
- Ready for import in DueDateBadge component

**Implementation Details**:
```typescript
export interface DueDateDisplay {
  text: string;
  colorClass: string;
  bgClass: string;
  isOverdue: boolean;
}

export function formatDueDate(dueAt: string | null): DueDateDisplay | null
```

## Outcome

- Impact: Date formatting utilities ready for UI components
- Tests: All 2 tasks acceptance criteria met
- Files: 1 new file created (dateUtils.ts), tasks.md updated
- Next prompts: /sp.implement T14-T17 for frontend components
- Reflection: Clean utility function with comprehensive date handling

## Evaluation notes (flywheel)

- Failure modes observed: None - clean utility implementation
- Graders run and results (PASS/FAIL): TypeScript compilation PASS
- Prompt variant (if applicable): Standard task range
- Next experiment (smallest change to try): Implement DateTimePicker and DueDateBadge components
