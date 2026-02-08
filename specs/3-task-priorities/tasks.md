# Tasks: Task Priorities (P1-P4) with Colored Flags & Sorting

**Feature Branch**: `3-task-priorities`
**Created**: 2026-01-16
**Plan**: [plan.md](./plan.md)
**Spec**: [spec.md](./spec.md)

---

## Summary

| Phase | Tasks | Priority | Effort | Status |
|-------|-------|----------|--------|--------|
| 1. Backend Schema Updates | T01-T04 | P1 | Low | ✅ Complete |
| 2. Backend Route Updates | T05-T07 | P1 | Medium | ✅ Complete |
| 3. Frontend Types & Utils | T08-T11 | P1 | Low | ✅ Complete |
| 4. Frontend Components | T12-T15 | P1 | Medium | ✅ Complete |

**Total Tasks**: 15
**Estimated Effort**: Low-Medium overall

---

## Phase 1: Backend Schema Updates

### T01: Add priority Field to Task Model

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: None

**Description**:
- Add `priority: Optional[int]` field to Task model in models.py
- Set `default=4` for backward compatibility (P4 = lowest)
- Add `ge=1, le=4` validation for valid range
- Add `index=True` for efficient sorting queries
- Position field after `due_at`, before `created_at`

**Affected Files**:
- `backend/models.py` (modify)

**Implementation**:
```python
priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)
```

**Test Steps**:
1. Start backend server: `uvicorn main:app --reload`
2. Verify server starts without errors
3. Check Swagger docs show Task model with priority field

**Acceptance Criteria**:
- [x] Task model includes `priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)`
- [x] Backend starts without errors
- [x] Database table auto-updates (SQLModel create_all)

**Migration Note (Neon PostgreSQL)**:
```sql
-- Auto-migration should work, but if needed:
ALTER TABLE tasks ADD COLUMN priority INTEGER DEFAULT 4;
CREATE INDEX idx_tasks_priority ON tasks(priority);
```

---

### T02: Add priority to TaskCreateRequest Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `priority: Optional[int]` field to TaskCreateRequest
- Set `default=4` so new tasks default to lowest priority
- Add `ge=1, le=4` Pydantic validation
- Add description for API documentation

**Affected Files**:
- `backend/schemas.py` (modify)

**Implementation**:
```python
priority: Optional[int] = Field(
    default=4,
    ge=1,
    le=4,
    description="Task priority (1=highest/P1, 4=lowest/P4)"
)
```

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskCreateRequest schema shows priority as optional integer
3. Verify description mentions 1-4 range

**Acceptance Criteria**:
- [x] TaskCreateRequest includes optional `priority` field
- [x] Field has default=4
- [x] Validation rejects values outside 1-4

---

### T03: Add priority to TaskUpdateRequest Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `priority: Optional[int]` field to TaskUpdateRequest
- Set `default=None` so omitting preserves existing value
- Add `ge=1, le=4` Pydantic validation
- Add description explaining update behavior

**Affected Files**:
- `backend/schemas.py` (modify)

**Implementation**:
```python
priority: Optional[int] = Field(
    default=None,
    ge=1,
    le=4,
    description="Updated priority (1-4, omit to preserve existing)"
)
```

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskUpdateRequest schema shows priority as optional integer
3. Verify nullable behavior documented

**Acceptance Criteria**:
- [x] TaskUpdateRequest includes optional `priority` field
- [x] Field has default=None (omit to preserve)
- [x] Validation rejects values outside 1-4

---

### T04: Add priority to TaskResponse Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `priority: int` field to TaskResponse
- Field is required (always present in response)
- Defaults to 4 when serializing null/missing values
- Add description for API documentation

**Affected Files**:
- `backend/schemas.py` (modify)

**Implementation**:
```python
priority: int = Field(
    default=4,
    description="Task priority (1=highest/P1, 4=lowest/P4)"
)
```

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskResponse schema shows priority as integer
3. Verify example response shows priority field

**Acceptance Criteria**:
- [x] TaskResponse includes `priority: int`
- [x] Field defaults to 4 for existing tasks without priority
- [x] Field serializes correctly in JSON responses

---

## Phase 2: Backend Route Updates

### T05: Update create_task to Accept priority

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T02

**Description**:
- Update `create_task()` route to read `priority` from request
- Pass `priority` to Task constructor
- Value stored as-is (Pydantic handles validation)
- Default 4 applied if not provided

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Implementation**:
```python
task = Task(
    user_id=current_user.id,
    title=request.title,
    description=request.description,
    due_at=request.due_at,
    priority=request.priority,  # NEW
)
```

**Test Steps**:
1. POST to `/api/{user_id}/tasks` with:
   ```json
   {"title": "Test P1", "priority": 1}
   ```
2. Verify response includes `priority: 1`
3. POST without priority - verify task created with `priority: 4`
4. POST with `priority: 0` - verify 422 validation error

**Acceptance Criteria**:
- [x] Task created with priority when provided
- [x] Task created with priority=4 when not provided
- [x] Invalid priority (0, 5, "high") returns 422 validation error

---

### T06: Update update_task to Handle priority

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T03

**Description**:
- Update `update_task()` route to handle `priority` field
- Use `model_fields_set` pattern to check if priority was provided
- If `priority` is provided, update the field
- If `priority` is omitted from request, preserve existing value

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Implementation**:
```python
# After existing field updates
if "priority" in request.model_fields_set:
    task.priority = request.priority
```

**Test Steps**:
1. PUT to update task with `{"priority": 2}` - verify priority updated
2. PUT with only `{"title": "New"}` - verify priority unchanged
3. PUT with `{"priority": 5}` - verify 422 validation error

**Acceptance Criteria**:
- [x] Priority updates when provided with valid value (1-4)
- [x] Priority preserved when field omitted from request
- [x] Other task properties unchanged when only priority updated

---

### T07: Update list_tasks with Priority-First Sorting

**Priority**: P1 (Critical)
**Effort**: Medium
**Dependencies**: T01

**Description**:
- Update `list_tasks()` to sort tasks by priority first
- Sort order: priority ASC (P1 first) → overdue → due_at ASC → created_at DESC
- Modify existing SQLAlchemy order_by clause
- Null priorities treated as 4 (lowest)

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Implementation**:
```python
# Replace existing order_by with:
query = query.order_by(
    Task.priority.asc(),  # Priority first: P1 (1) before P4 (4)
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

**Test Steps**:
1. Create 3 tasks: P1 due tomorrow, P2 overdue, P4 no date
2. GET `/api/{user_id}/tasks`
3. Verify order: P1 → P2 → P4 (priority takes precedence over due date)

**Acceptance Criteria**:
- [x] P1 tasks appear before P2, P3, P4
- [x] Within same priority, overdue tasks appear first
- [x] Within same priority and no overdue, tasks sorted by due_at ascending
- [x] Tasks without due date appear last within their priority

---

## Phase 3: Frontend Types & Utils

### T08: Add priority to Task Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T04

**Description**:
- Add `priority: number` to Task interface
- Field is always present (1-4, default 4)
- Matches backend TaskResponse schema

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Implementation**:
```typescript
export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  due_at: string | null;
  priority: number;  // NEW: 1-4 (1=highest)
  created_at: string;
  updated_at: string;
}
```

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check Task interface includes priority field

**Acceptance Criteria**:
- [x] Task interface includes `priority: number`
- [x] No TypeScript compilation errors

---

### T09: Add priority to TaskCreateRequest Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T02

**Description**:
- Add `priority?: number` to TaskCreateRequest interface
- Field is optional (undefined = use default 4)
- Value is integer 1-4

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Implementation**:
```typescript
export interface TaskCreateRequest {
  title: string;
  description?: string;
  due_at?: string;
  priority?: number;  // NEW: 1-4 (optional, defaults to 4)
}
```

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check TaskCreateRequest interface includes priority field

**Acceptance Criteria**:
- [x] TaskCreateRequest includes optional `priority?: number`
- [x] No TypeScript compilation errors

---

### T10: Add priority to TaskUpdateRequest Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T03

**Description**:
- Add `priority?: number` to TaskUpdateRequest interface
- undefined = don't change existing value
- Value is integer 1-4

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Implementation**:
```typescript
export interface TaskUpdateRequest {
  title?: string;
  description?: string;
  due_at?: string | null;
  priority?: number;  // NEW: 1-4 (undefined = don't change)
}
```

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check TaskUpdateRequest interface includes priority field

**Acceptance Criteria**:
- [x] TaskUpdateRequest includes `priority?: number`
- [x] No TypeScript compilation errors

---

### T11: Create priorityUtils.ts Utility Functions

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T08

**Description**:
- Create new file `frontend/lib/priorityUtils.ts`
- Define `PriorityConfig` interface with label, colors, classes
- Create `PRIORITY_CONFIG` constant with all 4 priority configurations
- Implement `getPriorityConfig()` helper function

**Affected Files**:
- `frontend/lib/priorityUtils.ts` (create)

**Implementation**:
```typescript
/**
 * Priority utility functions for task priority display.
 */

export interface PriorityConfig {
  level: number;
  label: string;
  colorClass: string;
  bgClass: string;
  borderClass: string;
  selectedBg: string;
  hoverBg: string;
}

export const PRIORITY_CONFIG: Record<number, PriorityConfig> = {
  1: {
    level: 1,
    label: 'P1',
    colorClass: 'text-red-600',
    bgClass: 'bg-red-100',
    borderClass: 'border-red-500',
    selectedBg: 'bg-red-500 text-white',
    hoverBg: 'hover:bg-red-200',
  },
  2: {
    level: 2,
    label: 'P2',
    colorClass: 'text-orange-600',
    bgClass: 'bg-orange-100',
    borderClass: 'border-orange-500',
    selectedBg: 'bg-orange-500 text-white',
    hoverBg: 'hover:bg-orange-200',
  },
  3: {
    level: 3,
    label: 'P3',
    colorClass: 'text-blue-600',
    bgClass: 'bg-blue-100',
    borderClass: 'border-blue-500',
    selectedBg: 'bg-blue-500 text-white',
    hoverBg: 'hover:bg-blue-200',
  },
  4: {
    level: 4,
    label: 'P4',
    colorClass: 'text-gray-500',
    bgClass: 'bg-gray-100',
    borderClass: 'border-gray-300',
    selectedBg: 'bg-gray-400 text-white',
    hoverBg: 'hover:bg-gray-200',
  },
};

export function getPriorityConfig(priority: number | null | undefined): PriorityConfig {
  return PRIORITY_CONFIG[priority ?? 4] || PRIORITY_CONFIG[4];
}
```

**Test Steps**:
1. Import `getPriorityConfig` in another file
2. Test with priority 1 - verify red color classes
3. Test with null/undefined - verify returns P4 config
4. Verify TypeScript compiles without errors

**Acceptance Criteria**:
- [x] `PriorityConfig` interface is exported
- [x] `PRIORITY_CONFIG` constant contains all 4 priorities
- [x] `getPriorityConfig()` returns correct config for each priority
- [x] Null/undefined input returns P4 config

---

## Phase 4: Frontend Components

### T12: Create PrioritySelector Component

**Priority**: P1 (Critical)
**Effort**: Medium
**Dependencies**: T11

**Description**:
- Create new component `frontend/components/PrioritySelector.tsx`
- Horizontal button group with 4 priority options
- Each button: flag icon + label (P1, P2, P3, P4)
- Selected button shows solid color, unselected shows light color
- Touch-friendly with minimum 44px height, 60px width

**Affected Files**:
- `frontend/components/PrioritySelector.tsx` (create)

**Implementation**:
```tsx
'use client';

import { PRIORITY_CONFIG, getPriorityConfig } from '@/lib/priorityUtils';

interface PrioritySelectorProps {
  selected: number;
  onChange: (priority: number) => void;
  disabled?: boolean;
}

export default function PrioritySelector({
  selected,
  onChange,
  disabled = false
}: PrioritySelectorProps) {
  return (
    <div className="flex gap-2">
      {[1, 2, 3, 4].map((p) => {
        const config = getPriorityConfig(p);
        const isSelected = selected === p;
        return (
          <button
            key={p}
            type="button"
            onClick={() => onChange(p)}
            disabled={disabled}
            className={`flex-1 min-w-[60px] min-h-[44px] rounded-lg font-medium transition-colors ${
              isSelected
                ? config.selectedBg
                : `${config.bgClass} ${config.colorClass} ${config.hoverBg}`
            } disabled:opacity-50 disabled:cursor-not-allowed`}
          >
            <span className="flex items-center justify-center gap-1">
              <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                <path d="M3 6a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h6a1 1 0 110 2H4a1 1 0 01-1-1z" />
              </svg>
              {config.label}
            </span>
          </button>
        );
      })}
    </div>
  );
}
```

**Test Steps**:
1. Render PrioritySelector in a test page
2. Click P1 button - verify it becomes selected (solid red)
3. Click P3 button - verify P3 selected, P1 deselected
4. Test on mobile viewport (375px) - verify all 4 buttons visible and tappable

**Acceptance Criteria**:
- [x] 4 priority buttons render horizontally
- [x] Selected button shows solid color background
- [x] Unselected buttons show light background with colored text
- [x] Touch targets are at least 44px height
- [x] disabled prop prevents interaction

---

### T13: Create PriorityBadge Component

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T11

**Description**:
- Create new component `frontend/components/PriorityBadge.tsx`
- Display colored badge with flag icon and priority label
- Use `getPriorityConfig()` for colors
- Compact inline display similar to DueDateBadge

**Affected Files**:
- `frontend/components/PriorityBadge.tsx` (create)

**Implementation**:
```tsx
'use client';

import { getPriorityConfig } from '@/lib/priorityUtils';

interface PriorityBadgeProps {
  priority: number;
}

export default function PriorityBadge({ priority }: PriorityBadgeProps) {
  const config = getPriorityConfig(priority);

  return (
    <span
      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-medium ${config.colorClass} ${config.bgClass}`}
    >
      <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
        <path d="M3 6a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h6a1 1 0 110 2H4a1 1 0 01-1-1z" />
      </svg>
      {config.label}
    </span>
  );
}
```

**Test Steps**:
1. Render PriorityBadge with priority=1 - verify red badge with "P1"
2. Render with priority=2 - verify orange badge with "P2"
3. Render with priority=3 - verify blue badge with "P3"
4. Render with priority=4 - verify gray badge with "P4"

**Acceptance Criteria**:
- [x] Badge shows correct label (P1, P2, P3, P4)
- [x] Badge uses correct color classes for each priority
- [x] Badge includes flag icon
- [x] Badge is compact and inline

---

### T14: Add PrioritySelector to TaskForm

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T12, T09, T10

**Description**:
- Update TaskForm.tsx to include PrioritySelector
- Add priority state (number, default 4)
- Pre-fill priority when editing existing task
- Include priority in submit data
- Add label and field after Due Date, before buttons

**Affected Files**:
- `frontend/components/TaskForm.tsx` (modify)

**Changes**:
1. Import PrioritySelector component
2. Add `priority` state with useState (default: task?.priority ?? 4)
3. Add PrioritySelector field after Due Date picker
4. Include `priority` in submit data object

**Test Steps**:
1. Open Add Task form - verify priority selector appears with P4 selected
2. Select P1 - verify P1 button becomes selected
3. Submit - verify API receives priority=1
4. Edit task with P2 - verify P2 pre-selected
5. Change to P3 and save - verify priority updates

**Acceptance Criteria**:
- [x] PrioritySelector renders in form below Due Date
- [x] Default selection is P4 for new tasks
- [x] Edit mode pre-fills existing priority
- [x] Submit includes priority in request body
- [x] Form submits successfully with any priority (1-4)

---

### T15: Add PriorityBadge to TaskItem

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T13, T08

**Description**:
- Update TaskItem.tsx to display PriorityBadge
- Show badge before DueDateBadge in the flex container
- Badge renders for all tasks (always show priority)
- Use task.priority value

**Affected Files**:
- `frontend/components/TaskItem.tsx` (modify)

**Changes**:
1. Import PriorityBadge component
2. Add PriorityBadge before DueDateBadge in the flex container
3. Pass `task.priority` as prop

**Test Steps**:
1. View task with priority 1 - verify red P1 badge displays
2. View task with priority 4 - verify gray P4 badge displays
3. Verify badge position is before due date badge
4. Verify badge colors match priority level

**Acceptance Criteria**:
- [x] PriorityBadge renders for all tasks
- [x] Badge shows correct color for each priority
- [x] Badge position is before DueDateBadge
- [x] Badge visible on both desktop and mobile

---

## Migration Notes

### Database Migration (Neon PostgreSQL)

**Automatic (Development)**:
SQLModel's `create_all()` will automatically add the new column when the backend starts. No manual migration required for development.

**Manual (Production)**:
If automatic migration fails or for production deployments:

```sql
-- Add priority column with default
ALTER TABLE tasks ADD COLUMN priority INTEGER DEFAULT 4;

-- Add index for sorting performance
CREATE INDEX idx_tasks_priority ON tasks(priority);

-- Ensure existing tasks have default
UPDATE tasks SET priority = 4 WHERE priority IS NULL;
```

### Backward Compatibility

- Existing tasks remain unchanged (priority = NULL → treated as 4)
- All existing API calls continue to work
- Frontend gracefully handles tasks without explicit priority

---

## Execution Order

For optimal implementation flow, execute tasks in this order:

1. **Backend first** (T01-T07): Schema and API changes
2. **Frontend types** (T08-T11): TypeScript interfaces and utils
3. **Frontend components** (T12-T15): UI components

Run `/sp.implement T01-T04` to start with backend schema updates.

---

## Quick Reference

| Phase | Command | Tasks |
|-------|---------|-------|
| 1 | `/sp.implement T01-T04` | Backend schema |
| 2 | `/sp.implement T05-T07` | Backend routes |
| 3 | `/sp.implement T08-T11` | Frontend types/utils |
| 4 | `/sp.implement T12-T15` | Frontend components |
