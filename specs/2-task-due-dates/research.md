# Research: Task Due Dates & Relative Time Display

**Created**: 2026-01-15
**Status**: Complete
**Feature**: [spec.md](./spec.md)

## Executive Summary

This document captures technology decisions and research findings for implementing due dates with relative time display in the Todo Evolution web application.

---

## Research Topics

### 1. Date Picker Library Selection

**Decision**: Use `react-datepicker` with Tailwind CSS customization

**Rationale**:
- Mature library with proven stability (10+ years, widely used)
- Built-in time selection component (no separate implementation needed)
- Good TypeScript support via `@types/react-datepicker`
- Lighter installation footprint than shadcn/ui (no Radix UI required)
- Existing community solutions for Tailwind CSS styling

**Alternatives Considered**:

| Library | Pros | Cons | Decision |
|---------|------|------|----------|
| react-datepicker | Built-in time picker, mature, simple install | Requires CSS customization | **Selected** |
| shadcn/ui date-picker | Native Tailwind, excellent mobile UX | No built-in time picker, requires CLI setup | Considered |
| react-day-picker | Lightweight, headless | No time picker, more dev effort | Rejected |
| Native HTML5 input | Zero bundle size | Inconsistent browser UX, no calendar | Rejected |

**Implementation Notes**:
- Install: `npm install react-datepicker @types/react-datepicker`
- Use `showTimeSelect` prop for time selection
- Custom Tailwind wrapper for consistent styling
- Mobile: Use native picker via `withPortal` prop for bottom sheet behavior

---

### 2. Relative Time Formatting Library

**Decision**: Use `date-fns` for relative time calculations and formatting

**Rationale**:
- Tree-shakeable (import only what you need, ~3KB for relative time)
- TypeScript-first design
- No external dependencies
- `formatDistanceToNow` and `isAfter`/`isBefore` cover all use cases
- Works with native JavaScript Date objects

**Alternatives Considered**:

| Library | Size | Features | Decision |
|---------|------|----------|----------|
| date-fns | ~3KB (tree-shaken) | All needed functions | **Selected** |
| dayjs | ~2KB | Similar features, plugin-based | Good alternative |
| moment.js | ~70KB | Legacy, deprecated | Rejected |
| Intl.RelativeTimeFormat | 0KB (native) | Limited formatting options | Insufficient |

**Key Functions to Use**:
```typescript
import { formatDistanceToNow, isToday, isTomorrow, isPast, format, differenceInDays } from 'date-fns';
```

---

### 3. UTC Timestamp Handling

**Decision**: Store UTC in database, convert to local timezone on frontend display

**Rationale**:
- Backend stores `due_at` as UTC timestamp (PostgreSQL TIMESTAMPTZ)
- Frontend receives ISO 8601 string with Z suffix
- JavaScript Date automatically handles timezone conversion
- No timezone library needed (browser handles conversion)

**Implementation Pattern**:
```typescript
// Backend (Python): Store as UTC
due_at: datetime = Field(default=None)  # SQLModel stores as UTC

// Frontend (TypeScript): Display in local timezone
const localDate = new Date(task.due_at);  // Automatic conversion
format(localDate, "h:mm a");  // Shows in user's timezone
```

---

### 4. Sorting Implementation

**Decision**: Server-side sorting with PostgreSQL ORDER BY

**Rationale**:
- More efficient than client-side sorting
- Consistent sort order across page loads
- PostgreSQL handles NULLS LAST natively
- Single source of truth for sort order

**SQL Sort Logic**:
```sql
ORDER BY
  CASE WHEN due_at < NOW() THEN 0 ELSE 1 END,  -- Overdue first
  due_at ASC NULLS LAST,                        -- Upcoming by date
  created_at DESC                               -- Fallback: newest first
```

**SQLModel Implementation**:
```python
from sqlalchemy import case, func

query = query.order_by(
    case((Task.due_at < func.now(), 0), else_=1),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

---

### 5. Color Coding Strategy

**Decision**: Use Tailwind CSS color classes with text labels for accessibility

**Color Mapping**:

| State | Condition | Text Color | Background | Text Example |
|-------|-----------|------------|------------|--------------|
| Overdue | `due_at < now()` | `text-red-600` | `bg-red-50` | "Overdue 2 days" |
| Today | `isToday(due_at)` | `text-amber-600` | `bg-amber-50` | "Today at 5:00 PM" |
| Tomorrow | `isTomorrow(due_at)` | `text-blue-600` | `bg-blue-50` | "Tomorrow at 9:00 AM" |
| Future | `due_at > tomorrow` | `text-gray-500` | none | "In 5 days" or "Jan 25" |
| No date | `due_at === null` | `text-gray-400` | none | (hidden or "No due date") |

**Accessibility**:
- All color states include descriptive text labels
- Contrast ratios meet WCAG 2.1 AA standards
- Color is supplementary, not the only indicator

---

### 6. Mobile Date Picker UX

**Decision**: Use react-datepicker's `withPortal` mode on mobile

**Rationale**:
- Renders as bottom sheet overlay on mobile
- Prevents layout issues and horizontal scrolling
- Touch-friendly interface
- Falls back to inline calendar on desktop

**Detection Strategy**:
```typescript
const isMobile = typeof window !== 'undefined' && window.innerWidth < 640;
<DatePicker withPortal={isMobile} />
```

---

### 7. Existing Codebase Integration Points

**Backend Files to Modify**:

| File | Changes |
|------|---------|
| `backend/models.py` | Add `due_at: Optional[datetime]` field to Task |
| `backend/schemas.py` | Add `due_at` to TaskCreateRequest, TaskUpdateRequest, TaskResponse |
| `backend/routes/tasks.py` | Update sorting logic in `list_tasks()`, handle `due_at` in create/update |

**Frontend Files to Modify**:

| File | Changes |
|------|---------|
| `frontend/lib/types.ts` | Add `due_at: string \| null` to Task interface |
| `frontend/hooks/useTasks.ts` | No changes needed (already handles full Task object) |
| `frontend/components/TaskForm.tsx` | Add DatePicker input, manage due_at state |
| `frontend/components/TaskItem.tsx` | Add DueDateBadge component for relative time display |
| `frontend/components/TaskList.tsx` | No changes needed (sorting handled by backend) |

**New Frontend Files**:

| File | Purpose |
|------|---------|
| `frontend/components/DateTimePicker.tsx` | Wrapper component for react-datepicker |
| `frontend/components/DueDateBadge.tsx` | Relative time display with color coding |
| `frontend/lib/dateUtils.ts` | Utility functions for date formatting |

---

### 8. Database Migration Strategy

**Decision**: Rely on SQLModel's auto-create behavior (existing pattern)

**Rationale**:
- Neon PostgreSQL supports adding nullable columns
- SQLModel `create_all()` handles schema updates
- No data migration needed (new column is nullable)
- Consistent with existing Phase II approach

**Alternative for Production**:
- Use Alembic for formal migrations
- Out of scope for hackathon (noted for future)

---

## Dependencies to Add

### Backend (requirements.txt)
```
# No new dependencies needed - datetime is built-in
```

### Frontend (package.json)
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

---

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Date picker mobile UX issues | Medium | High | Use `withPortal` mode, test on 375px |
| Timezone confusion | Low | Medium | Clear UTC storage, browser-side conversion |
| Sorting performance | Low | Low | Database indexes on `due_at` column |
| Bundle size increase | Low | Low | date-fns tree-shaking keeps size minimal |

---

## Conclusion

All technology decisions have been made with clear rationales. The implementation can proceed using:

1. **react-datepicker** for calendar/time selection
2. **date-fns** for relative time formatting
3. **Server-side sorting** via PostgreSQL ORDER BY
4. **Tailwind CSS** color classes for urgency visualization
5. **SQLModel auto-create** for database schema updates

No NEEDS CLARIFICATION items remain. Ready for Phase 1 (data-model.md and contracts).
