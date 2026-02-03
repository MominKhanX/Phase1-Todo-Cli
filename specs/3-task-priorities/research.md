# Research: Task Priorities Implementation

**Feature**: 3-task-priorities
**Date**: 2026-01-16

---

## Technology Decisions

### 1. Priority Data Type

**Decision**: Use `Optional[int]` with values 1-4

**Rationale**:
- Integer sorting is efficient at database level
- 1-4 range is compact and follows Todoist convention (P1 = highest)
- Lower number = higher priority for intuitive ASC sorting
- Optional with default 4 ensures backward compatibility

**Alternatives Considered**:
- String enum ("P1", "P2"...) - Rejected: Less efficient for sorting
- 0-3 range - Rejected: 1-4 is more intuitive for users

### 2. Priority Selector UI Pattern

**Decision**: Button group with 4 horizontal flag buttons

**Rationale**:
- Single-click selection (faster than dropdown)
- Visual preview of colors before selection
- Mobile-friendly with 44x44px touch targets
- Matches Todoist's selector pattern

**Implementation**:
```tsx
// PrioritySelector component structure
<div className="flex gap-2">
  {[1, 2, 3, 4].map((p) => (
    <button
      key={p}
      onClick={() => setPriority(p)}
      className={`min-w-[44px] min-h-[44px] rounded ${colorClasses[p]}`}
    />
  ))}
</div>
```

### 3. Color Scheme

**Decision**: Use Tailwind's 500-level colors for consistency

| Priority | Background | Text | Border | Meaning |
|----------|------------|------|--------|---------|
| P1 | bg-red-100 | text-red-600 | border-red-500 | Critical/Urgent |
| P2 | bg-orange-100 | text-orange-600 | border-orange-500 | High |
| P3 | bg-blue-100 | text-blue-600 | border-blue-500 | Medium |
| P4 | bg-gray-100 | text-gray-500 | border-gray-300 | Low (default) |

**Rationale**:
- Red for urgent (universal color coding)
- Orange for high (between red and neutral)
- Blue for medium (professional, calm)
- Gray for low (subtle, doesn't distract)

### 4. Sorting Logic

**Decision**: Three-level server-side sort

**Sort Order**:
1. `priority ASC` (1 first, 4 last)
2. `due_at ASC NULLS LAST` (overdue → upcoming → no date)
3. `created_at DESC` (newest first within same priority/date)

**SQLAlchemy Implementation**:
```python
query = query.order_by(
    Task.priority.asc(),  # P1 first
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

### 5. Database Migration

**Decision**: Use SQLModel auto-create with default value

**Rationale**:
- SQLModel's `create_all()` handles column addition
- Default value ensures existing tasks get P4
- No manual migration script needed for development
- For production: Document ALTER TABLE as backup

**Migration Note**:
```sql
-- Production backup command (if auto-create fails)
ALTER TABLE tasks ADD COLUMN priority INTEGER DEFAULT 4;
CREATE INDEX idx_tasks_priority ON tasks(priority);
```

### 6. Validation Strategy

**Backend Validation**:
- Pydantic `Field(ge=1, le=4)` for range validation
- `Optional[int] = 4` for default handling
- 422 error for invalid values

**Frontend Validation**:
- UI only allows 1-4 selection (no free text)
- No client-side validation needed

---

## Existing Patterns to Follow

### Backend Patterns (from routes/tasks.py)

1. **Field handling in update**: Use `model_fields_set` pattern
   ```python
   if "priority" in request.model_fields_set:
       task.priority = request.priority
   ```

2. **Sorting with SQLAlchemy**: Already uses `case()` and `func.now()`

3. **Schema pattern**: Separate Create/Update/Response schemas

### Frontend Patterns (from components)

1. **State management**: useState for form fields
2. **Conditional styling**: Template literals with Tailwind classes
3. **Mobile-first**: flex-col-reverse sm:flex-row pattern
4. **Touch targets**: min-w-[44px] min-h-[44px]

---

## File Changes Summary

| File | Change Type | Description |
|------|-------------|-------------|
| backend/models.py | Modify | Add `priority` field to Task |
| backend/schemas.py | Modify | Add `priority` to all Task schemas |
| backend/routes/tasks.py | Modify | Update create, update, list sorting |
| frontend/lib/types.ts | Modify | Add `priority` to Task interfaces |
| frontend/components/PrioritySelector.tsx | Create | New priority button group |
| frontend/components/PriorityBadge.tsx | Create | New colored badge |
| frontend/components/TaskForm.tsx | Modify | Add PrioritySelector |
| frontend/components/TaskItem.tsx | Modify | Add PriorityBadge |

---

## Risk Assessment

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Existing tasks break | Low | High | Default priority=4 handles null |
| Sort order confusion | Low | Medium | Clear visual priority badges |
| Mobile usability | Low | Medium | 44px touch targets, button group |
| Database migration fail | Low | Medium | Document manual ALTER TABLE |

---

## Performance Considerations

1. **Index on priority**: Added for efficient sorting
2. **Server-side sort**: No client-side re-sorting needed
3. **Badge rendering**: Simple conditional, no computation
4. **Selector**: Static 4 buttons, no dynamic generation
