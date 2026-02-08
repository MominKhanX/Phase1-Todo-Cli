# Quickstart: Task Due Dates Implementation

**Created**: 2026-01-15
**Feature**: Task Due Dates & Relative Time Display
**Estimated Effort**: Low-Medium (extends existing patterns)

## Prerequisites

Before implementing this feature, ensure:

1. Phase II (Multi-user JWT webapp) is fully functional
2. Backend running at `http://localhost:8000`
3. Frontend running at `http://localhost:3000`
4. You're on the `2-task-due-dates` branch

## Implementation Order

Execute tasks in this sequence to maintain a working system:

```
Backend Schema → Backend Routes → Frontend Types → Frontend Components
```

---

## Phase 1: Backend Changes (Effort: Low)

### Step 1.1: Update Task Model

**File**: `backend/models.py`

Add `due_at` field to Task class:

```python
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    # ... existing fields ...
    due_at: Optional[datetime] = Field(default=None, index=True)  # ADD THIS
```

### Step 1.2: Update Schemas

**File**: `backend/schemas.py`

Update TaskCreateRequest, TaskUpdateRequest, and TaskResponse:

```python
# In TaskCreateRequest
due_at: Optional[datetime] = Field(default=None, description="Optional due date")

# In TaskUpdateRequest
due_at: Optional[datetime] = Field(default=None, description="Updated due date")

# In TaskResponse
due_at: Optional[datetime] = Field(default=None, description="Due date (UTC)")
```

### Step 1.3: Update Task Routes

**File**: `backend/routes/tasks.py`

1. Update `list_tasks()` sorting logic:

```python
from sqlalchemy import case, func

# Replace existing order_by with:
query = query.order_by(
    case((Task.due_at.isnot(None) & (Task.due_at < func.now()), 0), else_=1),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

2. Update `create_task()` to include due_at:

```python
task = Task(
    user_id=current_user.id,
    title=request.title,
    description=request.description,
    due_at=request.due_at,  # ADD THIS
)
```

3. Update `update_task()` to handle due_at:

```python
if request.due_at is not None:
    task.due_at = request.due_at
```

### Step 1.4: Verify Backend

```bash
# Restart backend
cd backend && uvicorn main:app --reload

# Test create with due date
curl -X POST http://localhost:8000/api/USER_ID/tasks \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test task", "due_at": "2026-01-20T17:00:00Z"}'
```

---

## Phase 2: Frontend Dependencies (Effort: Low)

### Step 2.1: Install Packages

```bash
cd frontend
npm install date-fns react-datepicker
npm install -D @types/react-datepicker
```

### Step 2.2: Update TypeScript Types

**File**: `frontend/lib/types.ts`

```typescript
export interface Task {
  // ... existing fields ...
  due_at: string | null;  // ADD THIS
}

export interface TaskCreateRequest {
  title: string;
  description?: string;
  due_at?: string;  // ADD THIS
}

export interface TaskUpdateRequest {
  title?: string;
  description?: string;
  due_at?: string | null;  // ADD THIS
}
```

---

## Phase 3: Frontend Components (Effort: Medium)

### Step 3.1: Create Date Utilities

**File**: `frontend/lib/dateUtils.ts` (new file)

```typescript
import { format, isToday, isTomorrow, isPast, differenceInDays } from 'date-fns';

export interface DueDateDisplay {
  text: string;
  colorClass: string;
  bgClass: string;
  isOverdue: boolean;
}

export function formatDueDate(dueAt: string | null): DueDateDisplay | null {
  if (!dueAt) return null;

  const date = new Date(dueAt);
  const now = new Date();

  if (isPast(date) && !isToday(date)) {
    const days = differenceInDays(now, date);
    return {
      text: `Overdue ${days} day${days !== 1 ? 's' : ''}`,
      colorClass: 'text-red-600',
      bgClass: 'bg-red-50',
      isOverdue: true
    };
  }

  if (isToday(date)) {
    return {
      text: `Today at ${format(date, 'h:mm a')}`,
      colorClass: 'text-amber-600',
      bgClass: 'bg-amber-50',
      isOverdue: false
    };
  }

  if (isTomorrow(date)) {
    return {
      text: `Tomorrow at ${format(date, 'h:mm a')}`,
      colorClass: 'text-blue-600',
      bgClass: 'bg-blue-50',
      isOverdue: false
    };
  }

  const days = differenceInDays(date, now);
  if (days <= 30) {
    return {
      text: `In ${days} days`,
      colorClass: 'text-gray-500',
      bgClass: '',
      isOverdue: false
    };
  }

  return {
    text: format(date, 'MMM d'),
    colorClass: 'text-gray-500',
    bgClass: '',
    isOverdue: false
  };
}
```

### Step 3.2: Create DueDateBadge Component

**File**: `frontend/components/DueDateBadge.tsx` (new file)

```typescript
'use client';

import { formatDueDate } from '@/lib/dateUtils';

interface DueDateBadgeProps {
  dueAt: string | null;
}

export default function DueDateBadge({ dueAt }: DueDateBadgeProps) {
  const display = formatDueDate(dueAt);
  if (!display) return null;

  return (
    <span className={`inline-flex items-center px-2 py-1 rounded text-xs font-medium ${display.colorClass} ${display.bgClass}`}>
      {display.text}
    </span>
  );
}
```

### Step 3.3: Create DateTimePicker Component

**File**: `frontend/components/DateTimePicker.tsx` (new file)

```typescript
'use client';

import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';

interface DateTimePickerProps {
  selected: Date | null;
  onChange: (date: Date | null) => void;
  placeholder?: string;
}

export default function DateTimePicker({ selected, onChange, placeholder }: DateTimePickerProps) {
  return (
    <DatePicker
      selected={selected}
      onChange={onChange}
      showTimeSelect
      timeFormat="HH:mm"
      timeIntervals={15}
      dateFormat="MMM d, yyyy h:mm aa"
      placeholderText={placeholder || "Select due date"}
      isClearable
      className="input-field w-full"
      wrapperClassName="w-full"
    />
  );
}
```

### Step 3.4: Update TaskForm

**File**: `frontend/components/TaskForm.tsx`

Add due date picker to the form:

```typescript
// Add import
import DateTimePicker from './DateTimePicker';

// Add state
const [dueAt, setDueAt] = useState<Date | null>(
  task?.due_at ? new Date(task.due_at) : null
);

// Add to form data
const data = {
  title: trimmedTitle,
  description: description.trim() || undefined,
  due_at: dueAt?.toISOString(),  // ADD THIS
};

// Add to form JSX (after description field)
<div>
  <label className="block text-sm font-medium text-gray-700 mb-1">
    Due Date
  </label>
  <DateTimePicker
    selected={dueAt}
    onChange={setDueAt}
    placeholder="No due date"
  />
</div>
```

### Step 3.5: Update TaskItem

**File**: `frontend/components/TaskItem.tsx`

Add due date badge display:

```typescript
// Add import
import DueDateBadge from './DueDateBadge';

// Add after description in JSX
{task.due_at && (
  <div className="mt-2">
    <DueDateBadge dueAt={task.due_at} />
  </div>
)}
```

---

## Phase 4: Testing Checklist

### Backend Tests

- [ ] Create task with due date → due_at saved correctly
- [ ] Create task without due date → due_at is null
- [ ] Update task to add due date → due_at updates
- [ ] Update task to clear due date → due_at becomes null
- [ ] List tasks → sorted by urgency (overdue first)

### Frontend Tests

- [ ] Date picker opens on click
- [ ] Can select date and time
- [ ] Can clear selected date
- [ ] Due date badge shows correct text
- [ ] Overdue tasks show red badge
- [ ] Today tasks show amber badge
- [ ] Tomorrow tasks show blue badge
- [ ] Future tasks show gray text
- [ ] Mobile: picker works at 375px width

---

## Verification Commands

```bash
# Backend health check
curl http://localhost:8000/docs

# Create task with due date
curl -X POST http://localhost:8000/api/USER_ID/tasks \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test", "due_at": "2026-01-20T17:00:00Z"}'

# List tasks (verify sort order)
curl http://localhost:8000/api/USER_ID/tasks \
  -H "Authorization: Bearer TOKEN"
```

---

## Common Issues

| Issue | Solution |
|-------|----------|
| Date picker CSS not loading | Import `react-datepicker/dist/react-datepicker.css` |
| Timezone confusion | Store UTC, display converts automatically |
| Sort not working | Check SQLModel ORDER BY syntax |
| due_at not updating | Ensure schema includes field |

---

## Next Steps

After implementation:

1. Run `/sp.implement` to generate all code
2. Test all scenarios manually
3. Commit changes with message: `feat: add due dates with relative time display`
