# Implementation Plan: Task Priorities (P1-P4)

**Feature Branch**: `3-task-priorities`
**Created**: 2026-01-16
**Spec**: [spec.md](./spec.md)
**Research**: [research.md](./research.md)
**Data Model**: [data-model.md](./data-model.md)

---

## 1. Overall Architecture Overview

### High-Level Flow

```
User Action → Frontend Form → API Request → Backend Validation → Database → Response → UI Update
     ↓              ↓              ↓              ↓              ↓          ↓          ↓
Set Priority → PrioritySelector → POST/PUT → Pydantic 1-4 → priority col → JSON → PriorityBadge
```

### Affected Files

| Layer | File | Change Type | Effort |
|-------|------|-------------|--------|
| Backend Model | `backend/models.py` | Modify | Low |
| Backend Schema | `backend/schemas.py` | Modify | Low |
| Backend Routes | `backend/routes/tasks.py` | Modify | Medium |
| Frontend Types | `frontend/lib/types.ts` | Modify | Low |
| Frontend Util | `frontend/lib/priorityUtils.ts` | Create | Low |
| Frontend Component | `frontend/components/PrioritySelector.tsx` | Create | Medium |
| Frontend Component | `frontend/components/PriorityBadge.tsx` | Create | Low |
| Frontend Component | `frontend/components/TaskForm.tsx` | Modify | Low |
| Frontend Component | `frontend/components/TaskItem.tsx` | Modify | Low |

### Sort Order Logic

```
1. priority ASC (1 → 4)
2. CASE: overdue tasks first (due_at < now → 0, else → 1)
3. due_at ASC NULLS LAST
4. created_at DESC
```

---

## 2. Backend Implementation Phases

### Phase 1: Backend Schema Updates (Effort: Low)

**Tasks**:
- T01: Add `priority` field to Task model
- T02: Add `priority` to TaskCreateRequest schema
- T03: Add `priority` to TaskUpdateRequest schema
- T04: Add `priority` to TaskResponse schema

**Technical Details**:

```python
# models.py - T01
priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)

# schemas.py - T02
priority: Optional[int] = Field(
    default=4,
    ge=1,
    le=4,
    description="Task priority (1=highest, 4=lowest)"
)

# schemas.py - T03
priority: Optional[int] = Field(
    default=None,
    ge=1,
    le=4,
    description="Updated priority (1-4)"
)

# schemas.py - T04
priority: int = Field(
    ...,
    description="Task priority (1=highest, 4=lowest)"
)
```

### Phase 2: Backend Route Updates (Effort: Medium)

**Tasks**:
- T05: Update `create_task()` to accept priority
- T06: Update `update_task()` to handle priority
- T07: Update `list_tasks()` with priority-first sorting

**Technical Details**:

```python
# routes/tasks.py - T05 (create_task)
task = Task(
    user_id=current_user.id,
    title=request.title,
    description=request.description,
    due_at=request.due_at,
    priority=request.priority,  # NEW
)

# routes/tasks.py - T06 (update_task)
if "priority" in request.model_fields_set:
    task.priority = request.priority

# routes/tasks.py - T07 (list_tasks)
query = query.order_by(
    Task.priority.asc(),  # Priority first
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

---

## 3. Frontend Implementation Phases

### Phase 3: Frontend Dependencies (Effort: Low)

**Tasks**:
- T08: Add `priority` to Task interface
- T09: Add `priority` to TaskCreateRequest interface
- T10: Add `priority` to TaskUpdateRequest interface
- T11: Create `priorityUtils.ts` with helper functions

**Technical Details**:

```typescript
// types.ts - T08, T09, T10
priority: number;  // Task interface
priority?: number; // TaskCreateRequest
priority?: number; // TaskUpdateRequest

// lib/priorityUtils.ts - T11
export interface PriorityConfig {
  label: string;
  colorClass: string;
  bgClass: string;
  borderClass: string;
}

export const PRIORITY_CONFIG: Record<number, PriorityConfig> = {
  1: { label: 'P1', colorClass: 'text-red-600', bgClass: 'bg-red-100', borderClass: 'border-red-500' },
  2: { label: 'P2', colorClass: 'text-orange-600', bgClass: 'bg-orange-100', borderClass: 'border-orange-500' },
  3: { label: 'P3', colorClass: 'text-blue-600', bgClass: 'bg-blue-100', borderClass: 'border-blue-500' },
  4: { label: 'P4', colorClass: 'text-gray-500', bgClass: 'bg-gray-100', borderClass: 'border-gray-300' },
};

export function getPriorityConfig(priority: number | null | undefined): PriorityConfig {
  return PRIORITY_CONFIG[priority ?? 4] || PRIORITY_CONFIG[4];
}
```

### Phase 4: Frontend Components (Effort: Medium)

**Tasks**:
- T12: Create PrioritySelector component
- T13: Create PriorityBadge component
- T14: Add PrioritySelector to TaskForm
- T15: Add PriorityBadge to TaskItem

**Technical Details**:

```tsx
// components/PrioritySelector.tsx - T12
interface PrioritySelectorProps {
  selected: number;
  onChange: (priority: number) => void;
  disabled?: boolean;
}

// Horizontal button group with 4 flag buttons
// Each button: 44x44px, colored background, flag icon + label

// components/PriorityBadge.tsx - T13
interface PriorityBadgeProps {
  priority: number;
}

// Colored badge with flag icon and label (P1, P2, etc.)
// Uses priorityUtils.getPriorityConfig()

// components/TaskForm.tsx - T14
// Add priority state: const [priority, setPriority] = useState(task?.priority ?? 4)
// Add PrioritySelector between Due Date and buttons
// Include priority in submit data

// components/TaskItem.tsx - T15
// Add PriorityBadge next to DueDateBadge
// Position: before due date badge in the flex container
```

---

## 4. Integration & Sorting Logic

### Server-Side Sort Implementation

The list endpoint already uses SQLAlchemy sorting. We extend it:

```python
# Current (due date sorting):
query = query.order_by(
    case((Task.due_at.isnot(None) & (Task.due_at < func.now()), 0), else_=1),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)

# New (priority + due date sorting):
query = query.order_by(
    Task.priority.asc(),  # P1 (1) before P4 (4)
    case((Task.due_at.isnot(None) & (Task.due_at < func.now()), 0), else_=1),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

### Sort Behavior Examples

| Task | Priority | Due | Expected Order |
|------|----------|-----|----------------|
| A | P1 | Overdue | 1st |
| B | P1 | Tomorrow | 2nd |
| C | P2 | Overdue | 3rd |
| D | P2 | None | 4th |
| E | P4 | Today | 5th |
| F | P4 | None | 6th |

---

## 5. UX & Visual Design Guidelines

### Color Palette (Tailwind)

| Priority | Badge BG | Badge Text | Selector Active | Selector Hover |
|----------|----------|------------|-----------------|----------------|
| P1 | bg-red-100 | text-red-600 | bg-red-500 text-white | hover:bg-red-200 |
| P2 | bg-orange-100 | text-orange-600 | bg-orange-500 text-white | hover:bg-orange-200 |
| P3 | bg-blue-100 | text-blue-600 | bg-blue-500 text-white | hover:bg-blue-200 |
| P4 | bg-gray-100 | text-gray-500 | bg-gray-400 text-white | hover:bg-gray-200 |

### PrioritySelector Design

```
┌─────────────────────────────────────────────┐
│ Priority                                     │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐                 │
│ │ P1 │ │ P2 │ │ P3 │ │ P4 │  ← Button group │
│ │ 🚩 │ │ 🚩 │ │ 🚩 │ │ 🚩 │                 │
│ └────┘ └────┘ └────┘ └────┘                 │
└─────────────────────────────────────────────┘
Selected: solid color bg, white text
Unselected: light color bg, colored text
Each button: min-w-[60px] min-h-[44px]
```

### PriorityBadge Design

```
┌─────────────────────────────────────────────┐
│ ✓ Buy groceries                             │
│   Get milk and bread                        │
│   [🚩 P1] [📅 Today] Created Jan 15        │
│   ↑ Priority badge (same style as due date)│
└─────────────────────────────────────────────┘
```

### Mobile Responsiveness

- Selector buttons: 60px wide on mobile, fit 4 in a row
- Touch targets: minimum 44x44px
- Badge: compact inline display

---

## 6. Edge Cases & Error Handling

### Invalid Priority Values

| Scenario | Backend | Frontend |
|----------|---------|----------|
| priority = 0 | 422 Validation Error | UI doesn't allow |
| priority = 5 | 422 Validation Error | UI doesn't allow |
| priority = "high" | 422 Validation Error | TypeScript prevents |
| priority = null (create) | Use default 4 | Use default 4 |
| priority omitted (update) | Preserve existing | Don't include in request |

### Existing Tasks (Backward Compatibility)

```python
# Database: priority = NULL for existing tasks
# API Response: priority defaults to 4 in serialization
# Frontend: treats null/undefined as 4
```

### Sorting Edge Cases

| Case | Behavior |
|------|----------|
| All tasks same priority | Sort by due date, then created |
| All P1 with no due dates | Sort by created_at DESC |
| Mixed null/4 priorities | Null treated as 4 |
| Completed tasks | Same sorting, just visually muted |

---

## 7. Testing Plan

### Phase 1: Backend Schema Tests (T01-T04)

| Test | Steps | Expected |
|------|-------|----------|
| Server starts | `uvicorn main:app` | No errors |
| Swagger shows priority | Check `/docs` | Field visible in schemas |
| Default value works | Create task without priority | priority = 4 in response |

### Phase 2: Backend Route Tests (T05-T07)

| Test | Steps | Expected |
|------|-------|----------|
| Create with P1 | POST with priority=1 | Task created with P1 |
| Update priority | PUT with priority=2 | Priority changes, others unchanged |
| List sorted | Create P1, P4, P2 tasks | Order: P1, P2, P4 |
| Priority + due date | Create P1 tomorrow, P2 overdue | P1 first (priority > due date) |

### Phase 3: Frontend Component Tests (T08-T15)

| Test | Steps | Expected |
|------|-------|----------|
| TypeScript compiles | `npm run build` | No type errors |
| Selector renders | Open Add Task form | 4 priority buttons visible |
| Badge displays | View task with P1 | Red P1 badge shows |
| Form submits priority | Create P1 task | API receives priority=1 |
| Edit prefills | Edit P2 task | P2 button selected |
| Mobile selector | 375px viewport | All 4 buttons accessible |

### Integration Tests (Manual)

| Test | Steps | Expected |
|------|-------|----------|
| Full flow P1 | Create P1 task, verify list position | Top of list, red badge |
| Full flow P4 | Create P4 task (default) | Bottom of list, gray badge |
| Change priority | Edit P4 → P1 | Moves to top after save |
| Priority + overdue | Create P1 due yesterday | Red badge + red border |
| Refresh persistence | Create P2, refresh page | P2 still shows |

---

## 8. Deployment & Migration Notes

### Database Migration

**Development (Auto)**:
- SQLModel `create_all()` adds column automatically
- Default value ensures backward compatibility
- No manual intervention needed

**Production (Manual Backup)**:
```sql
-- Run if auto-migration fails
BEGIN;

-- Add column
ALTER TABLE tasks
ADD COLUMN IF NOT EXISTS priority INTEGER DEFAULT 4;

-- Add index
CREATE INDEX IF NOT EXISTS idx_tasks_priority
ON tasks(priority);

-- Ensure no nulls
UPDATE tasks SET priority = 4 WHERE priority IS NULL;

COMMIT;
```

### Environment Considerations

| Environment | Migration | Notes |
|-------------|-----------|-------|
| Local dev | Auto | SQLModel handles |
| Neon PostgreSQL | Auto | create_all() works |
| Production | Verify | Check column exists |

### Rollback Plan

```sql
-- If rollback needed
ALTER TABLE tasks DROP COLUMN priority;
DROP INDEX IF EXISTS idx_tasks_priority;
```

---

## 9. Implementation Order

### Execution Phases

| Phase | Tasks | Priority | Effort | Dependencies |
|-------|-------|----------|--------|--------------|
| 1. Backend Schema | T01-T04 | P1 | Low | None |
| 2. Backend Routes | T05-T07 | P1 | Medium | Phase 1 |
| 3. Frontend Types | T08-T11 | P1 | Low | Phase 2 |
| 4. Frontend Components | T12-T15 | P1 | Medium | Phase 3 |

### Task Breakdown Summary

| ID | Description | File(s) | Effort |
|----|-------------|---------|--------|
| T01 | Add priority field to Task model | models.py | Low |
| T02 | Add priority to TaskCreateRequest | schemas.py | Low |
| T03 | Add priority to TaskUpdateRequest | schemas.py | Low |
| T04 | Add priority to TaskResponse | schemas.py | Low |
| T05 | Update create_task() for priority | routes/tasks.py | Low |
| T06 | Update update_task() for priority | routes/tasks.py | Low |
| T07 | Update list_tasks() with priority sort | routes/tasks.py | Medium |
| T08 | Add priority to Task interface | types.ts | Low |
| T09 | Add priority to TaskCreateRequest | types.ts | Low |
| T10 | Add priority to TaskUpdateRequest | types.ts | Low |
| T11 | Create priorityUtils.ts | lib/priorityUtils.ts | Low |
| T12 | Create PrioritySelector component | components/PrioritySelector.tsx | Medium |
| T13 | Create PriorityBadge component | components/PriorityBadge.tsx | Low |
| T14 | Add PrioritySelector to TaskForm | components/TaskForm.tsx | Low |
| T15 | Add PriorityBadge to TaskItem | components/TaskItem.tsx | Low |

### Quick Reference

| Phase | Command | Tasks |
|-------|---------|-------|
| 1 | `/sp.implement T01-T04` | Backend schema |
| 2 | `/sp.implement T05-T07` | Backend routes |
| 3 | `/sp.implement T08-T11` | Frontend types/utils |
| 4 | `/sp.implement T12-T15` | Frontend components |

---

## 10. Success Criteria Mapping

| Success Criterion | Implementation | Verification |
|-------------------|----------------|--------------|
| SC-001: Priority set in <2s | Single-click selector | Manual test |
| SC-002: Badges visible in <500ms | Static CSS classes | Page load test |
| SC-003: Correct sort in <1s | Server-side SQL | Create tasks, verify order |
| SC-004: 100% backward compat | Default priority=4 | Check existing tasks |
| SC-005: Mobile works at 375px | 44px touch targets | Viewport test |
| SC-006: No regression | Existing tests pass | Run test suite |
| SC-007: Color differentiation | 4 distinct colors | Visual inspection |
| SC-008: No reorder flash | Server-sorted response | Page load test |
