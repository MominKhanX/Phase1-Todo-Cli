# Implementation Plan: Task Due Dates & Relative Time Display

**Feature Branch**: `2-task-due-dates`
**Created**: 2026-01-15
**Status**: Ready for Implementation
**Spec**: [spec.md](./spec.md)

---

## Technical Context

| Aspect | Value |
|--------|-------|
| Backend Framework | FastAPI + SQLModel + Neon PostgreSQL |
| Frontend Framework | Next.js 16+ App Router + TypeScript + Tailwind CSS |
| New Dependencies | date-fns (frontend), react-datepicker (frontend) |
| Database Change | Add `due_at` TIMESTAMPTZ nullable column |
| Breaking Changes | None (backward compatible) |

---

## Constitution Check

| Principle | Compliance | Notes |
|-----------|------------|-------|
| 1. Spec-Driven Development | ✅ Pass | Full spec created before planning |
| 2. Progressive Complexity | ✅ Pass | Extends existing Task entity, no new tables |
| 3. User-Centric Design | ✅ Pass | Color-coded urgency, mobile-responsive picker |
| 4. Clean Architecture | ✅ Pass | Backend sorting, frontend display only |
| 5. AI-First Development | ✅ Pass | All code via /sp.implement |
| 6. Security by Default | ✅ Pass | No new auth changes, user isolation preserved |
| 7. Observability | ✅ Pass | Standard error handling patterns |

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE                              │
├─────────────────────────────────────────────────────────────────────┤
│  TaskForm.tsx                    │  TaskItem.tsx                     │
│  ┌──────────────────────┐       │  ┌──────────────────────────┐     │
│  │ DateTimePicker       │       │  │ DueDateBadge             │     │
│  │ (react-datepicker)   │       │  │ (relative time display)  │     │
│  └──────────────────────┘       │  └──────────────────────────┘     │
├─────────────────────────────────────────────────────────────────────┤
│                          HOOKS / STATE                               │
│  useTasks.ts (unchanged) │ dateUtils.ts (new utility functions)     │
├─────────────────────────────────────────────────────────────────────┤
│                          API LAYER                                   │
│  types.ts (Task interface updated with due_at)                      │
└───────────────────────────────────┬─────────────────────────────────┘
                                    │ HTTP/JSON
┌───────────────────────────────────▼─────────────────────────────────┐
│                          BACKEND API                                 │
├─────────────────────────────────────────────────────────────────────┤
│  routes/tasks.py                                                     │
│  - Create: Accept due_at in request                                  │
│  - Update: Accept due_at in request (null to clear)                  │
│  - List: Sort by urgency (overdue → upcoming → undated)              │
├─────────────────────────────────────────────────────────────────────┤
│  schemas.py                        │  models.py                      │
│  TaskCreateRequest.due_at          │  Task.due_at: Optional[datetime]│
│  TaskUpdateRequest.due_at          │                                 │
│  TaskResponse.due_at               │                                 │
└───────────────────────────────────┬─────────────────────────────────┘
                                    │ SQLModel ORM
┌───────────────────────────────────▼─────────────────────────────────┐
│                          DATABASE                                    │
│  Neon PostgreSQL                                                     │
│  tasks table: + due_at TIMESTAMPTZ NULL (indexed)                   │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Implementation Phases

### Phase 1: Backend Schema Updates
**Effort**: Low | **Files**: 2 | **Risk**: Low

| Task | File | Description |
|------|------|-------------|
| T01 | backend/models.py | Add `due_at: Optional[datetime]` field with index |
| T02 | backend/schemas.py | Add `due_at` to TaskCreateRequest |
| T03 | backend/schemas.py | Add `due_at` to TaskUpdateRequest |
| T04 | backend/schemas.py | Add `due_at` to TaskResponse |

**Verification**:
- [ ] Backend starts without errors
- [ ] Swagger docs show due_at field in schemas
- [ ] Database table updated (check via psql or SQLModel create_all)

---

### Phase 2: Backend Route Updates
**Effort**: Medium | **Files**: 1 | **Risk**: Low

| Task | File | Description |
|------|------|-------------|
| T05 | backend/routes/tasks.py | Update `create_task()` to accept due_at |
| T06 | backend/routes/tasks.py | Update `update_task()` to handle due_at |
| T07 | backend/routes/tasks.py | Update `list_tasks()` with urgency sorting |

**Sorting Logic** (T07):
```python
from sqlalchemy import case, func

# Sort order: overdue first, then upcoming by date, then undated
query = query.order_by(
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

**Verification**:
- [ ] POST with due_at creates task correctly
- [ ] PUT with due_at updates task correctly
- [ ] PUT with due_at: null clears due date
- [ ] GET returns tasks sorted by urgency

---

### Phase 3: Frontend Dependencies
**Effort**: Low | **Files**: 2 | **Risk**: Low

| Task | File | Description |
|------|------|-------------|
| T08 | frontend/package.json | Add date-fns, react-datepicker dependencies |
| T09 | frontend/lib/types.ts | Add due_at to Task interface |
| T10 | frontend/lib/types.ts | Add due_at to TaskCreateRequest |
| T11 | frontend/lib/types.ts | Add due_at to TaskUpdateRequest |

**Dependencies to Add**:
```json
{
  "dependencies": {
    "date-fns": "^3.0.0",
    "react-datepicker": "^6.0.0"
  },
  "devDependencies": {
    "@types/react-datepicker": "^6.0.0"
  }
}
```

**Verification**:
- [ ] `npm install` succeeds
- [ ] TypeScript compiles without errors
- [ ] No runtime import errors

---

### Phase 4: Frontend Utility Functions
**Effort**: Low | **Files**: 1 (new) | **Risk**: Low

| Task | File | Description |
|------|------|-------------|
| T12 | frontend/lib/dateUtils.ts | Create formatDueDate() function |
| T13 | frontend/lib/dateUtils.ts | Define DueDateDisplay interface |

**Output Format**:

| Condition | Text | Color Class |
|-----------|------|-------------|
| Overdue | "Overdue X days" | text-red-600 |
| Today | "Today at HH:MM" | text-amber-600 |
| Tomorrow | "Tomorrow at HH:MM" | text-blue-600 |
| Future ≤30 days | "In X days" | text-gray-500 |
| Future >30 days | "MMM d" | text-gray-500 |
| No due date | null (hidden) | - |

**Verification**:
- [ ] Unit test formatDueDate with various dates
- [ ] Overdue dates return isOverdue: true
- [ ] Null input returns null

---

### Phase 5: Frontend Components
**Effort**: Medium | **Files**: 4 | **Risk**: Medium

| Task | File | Description |
|------|------|-------------|
| T14 | frontend/components/DateTimePicker.tsx | Create date/time picker wrapper |
| T15 | frontend/components/DueDateBadge.tsx | Create relative time badge |
| T16 | frontend/components/TaskForm.tsx | Add DateTimePicker to form |
| T17 | frontend/components/TaskItem.tsx | Add DueDateBadge display |

**DateTimePicker Component** (T14):
- Wraps react-datepicker
- Shows calendar + time selector
- Tailwind styled input
- Clearable (isClearable prop)
- Mobile portal mode for small screens

**DueDateBadge Component** (T15):
- Takes due_at string prop
- Returns colored badge with text
- Returns null if no due date

**TaskForm Updates** (T16):
- Add dueAt state (Date | null)
- Add DateTimePicker after description field
- Convert to ISO string on submit
- Pre-fill when editing existing task

**TaskItem Updates** (T17):
- Import DueDateBadge
- Render badge below description
- Apply overdue styling to task card (optional)

**Verification**:
- [ ] Date picker opens on click
- [ ] Time selection works
- [ ] Clear button works
- [ ] Badge shows correct colors
- [ ] Form submits with due_at
- [ ] Edit mode pre-fills due date

---

### Phase 6: Styling & Polish
**Effort**: Low | **Files**: 2 | **Risk**: Low

| Task | File | Description |
|------|------|-------------|
| T18 | frontend/components/TaskItem.tsx | Add visual distinction for overdue tasks |
| T19 | frontend/app/globals.css | Add react-datepicker Tailwind overrides (if needed) |

**Overdue Styling** (T18):
```tsx
<div className={`... ${task.due_at && isOverdue ? 'border-l-4 border-red-500' : ''}`}>
```

**Verification**:
- [ ] Overdue tasks have red left border
- [ ] Date picker matches app design
- [ ] Mobile layout works at 375px

---

### Phase 7: Integration Testing
**Effort**: Low | **Files**: 0 | **Risk**: Low

| Task | Description |
|------|-------------|
| T20 | Test: Create task with due date |
| T21 | Test: Create task without due date |
| T22 | Test: Edit task to add due date |
| T23 | Test: Edit task to remove due date |
| T24 | Test: Verify sort order (overdue first) |
| T25 | Test: Verify color coding accuracy |
| T26 | Test: Mobile responsiveness (375px) |
| T27 | Test: Completed task with due date styling |

---

## File Change Summary

### Backend Files

| File | Action | Changes |
|------|--------|---------|
| backend/models.py | Modify | Add due_at field |
| backend/schemas.py | Modify | Add due_at to 3 schemas |
| backend/routes/tasks.py | Modify | Update create, update, list |

### Frontend Files

| File | Action | Changes |
|------|--------|---------|
| frontend/package.json | Modify | Add 3 dependencies |
| frontend/lib/types.ts | Modify | Add due_at to interfaces |
| frontend/lib/dateUtils.ts | Create | Date formatting utilities |
| frontend/components/DateTimePicker.tsx | Create | Date picker wrapper |
| frontend/components/DueDateBadge.tsx | Create | Relative time badge |
| frontend/components/TaskForm.tsx | Modify | Add date picker field |
| frontend/components/TaskItem.tsx | Modify | Add badge display |
| frontend/app/globals.css | Modify | Optional picker styles |

---

## Edge Cases & Error Handling

| Scenario | Handling |
|----------|----------|
| Task due at midnight | Treat as end of day (23:59:59) |
| Invalid date string | Pydantic validation rejects |
| Far future date (>30 days) | Show actual date (e.g., "Mar 15") |
| Timezone differences | UTC storage, browser-side conversion |
| Just became overdue | Immediate red styling |
| Completed overdue task | Muted styling, keep badge |

---

## UX & Visual Design Guidelines

### Color Palette

| State | Text Color | Background | Tailwind Classes |
|-------|------------|------------|------------------|
| Overdue | #DC2626 | #FEF2F2 | text-red-600 bg-red-50 |
| Today | #D97706 | #FFFBEB | text-amber-600 bg-amber-50 |
| Tomorrow | #2563EB | #EFF6FF | text-blue-600 bg-blue-50 |
| Future | #6B7280 | none | text-gray-500 |

### Mobile Behavior

- Date picker renders as bottom sheet (portal mode)
- Touch-friendly time selector (15-minute intervals)
- No horizontal scroll from picker
- Minimum touch target: 44x44px

### Accessibility

- Color + text labels (not color alone)
- Keyboard navigation in picker
- Focus visible states
- ARIA labels on interactive elements

---

## Testing Plan

### Manual Test Scenarios

1. **Create with due date**
   - Open Add Task form
   - Click date field → calendar opens
   - Select date + time
   - Submit → task created with due date
   - ✅ Badge shows relative time

2. **Create without due date**
   - Open Add Task form
   - Leave date field empty
   - Submit → task created
   - ✅ No badge displayed

3. **Edit to add due date**
   - Click Edit on existing task
   - Add due date via picker
   - Save → task updated
   - ✅ Badge appears

4. **Edit to remove due date**
   - Click Edit on task with due date
   - Clear the date field
   - Save → task updated
   - ✅ Badge disappears

5. **Verify sort order**
   - Create 3 tasks: overdue, today, no date
   - Refresh page
   - ✅ Order: overdue → today → no date

6. **Mobile test (375px)**
   - Open in mobile viewport
   - Open date picker
   - ✅ Bottom sheet appears
   - ✅ No horizontal scroll

---

## Deployment & Migration Notes

### Database Migration

**Automatic (Development)**:
- SQLModel's `create_all()` adds nullable column
- No manual migration needed
- Existing tasks get `due_at = NULL`

**Manual (Production)**:
```sql
ALTER TABLE tasks ADD COLUMN due_at TIMESTAMPTZ NULL;
CREATE INDEX idx_tasks_due_at ON tasks(due_at);
```

### Deployment Checklist

- [ ] Backend: Install no new Python packages
- [ ] Frontend: Run `npm install` for new dependencies
- [ ] Database: Column auto-created on first start
- [ ] Environment: No new env vars needed

---

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Date picker styling conflicts | Low | Medium | Custom Tailwind wrapper |
| Timezone bugs | Low | High | UTC storage, browser conversion |
| Mobile UX issues | Medium | Medium | Portal mode, extensive testing |
| Sort performance | Low | Low | Database index on due_at |

---

## Artifacts Generated

| Artifact | Path | Status |
|----------|------|--------|
| Feature Spec | specs/2-task-due-dates/spec.md | ✅ Complete |
| Research | specs/2-task-due-dates/research.md | ✅ Complete |
| Data Model | specs/2-task-due-dates/data-model.md | ✅ Complete |
| API Contracts | specs/2-task-due-dates/contracts/openapi-updates.yaml | ✅ Complete |
| Quickstart | specs/2-task-due-dates/quickstart.md | ✅ Complete |
| Implementation Plan | specs/2-task-due-dates/plan.md | ✅ Complete |

---

## Next Steps

1. Run `/sp.tasks` to generate actionable tasks.md
2. Run `/sp.implement` to generate all code
3. Test manually per testing plan
4. Commit: `feat: add due dates with relative time display`
5. Create PR for review
