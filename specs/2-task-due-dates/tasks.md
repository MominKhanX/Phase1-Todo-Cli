# Tasks: Task Due Dates & Relative Time Display

**Feature Branch**: `2-task-due-dates`
**Created**: 2026-01-16
**Plan**: [plan.md](./plan.md)
**Spec**: [spec.md](./spec.md)

---

## Summary

| Phase | Tasks | Priority | Effort | Status |
|-------|-------|----------|--------|--------|
| 1. Backend Schema Updates | T01-T04 | P1 | Low | Complete |
| 2. Backend Route Updates | T05-T07 | P1 | Medium | Complete |
| 3. Frontend Dependencies | T08-T11 | P1 | Low | Complete |
| 4. Frontend Utilities | T12-T13 | P1 | Low | Complete |
| 5. Frontend Components | T14-T17 | P1 | Medium | Complete |
| 6. Styling & Polish | T18-T19 | P2 | Low | Complete |
| 7. Integration Testing | T20-T27 | P3 | Low | Pending |

**Total Tasks**: 27
**Estimated Effort**: Low-Medium overall

---

## Phase 1: Backend Schema Updates

### T01: Add due_at Field to Task Model

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: None

**Description**:
- Add `due_at: Optional[datetime]` field to Task model in models.py
- Set `default=None` for backward compatibility
- Add `index=True` for efficient sorting queries
- Field stores UTC timestamps (TIMESTAMPTZ in PostgreSQL)
- No changes to User model required

**Affected Files**:
- `backend/models.py` (modify)

**Test Steps**:
1. Start backend server: `uvicorn main:app --reload`
2. Verify server starts without errors
3. Check Swagger docs show Task model with due_at field

**Acceptance Criteria**:
- [x] Task model includes `due_at: Optional[datetime] = Field(default=None, index=True)`
- [x] Backend starts without errors
- [x] Database table auto-updates (SQLModel create_all)

---

### T02: Add due_at to TaskCreateRequest Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `due_at: Optional[datetime]` field to TaskCreateRequest
- Field is optional (nullable) - tasks can be created without due date
- Add description for API documentation
- Accept ISO 8601 datetime format

**Affected Files**:
- `backend/schemas.py` (modify)

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskCreateRequest schema shows due_at as optional datetime

**Acceptance Criteria**:
- [x] TaskCreateRequest includes optional `due_at` field
- [x] Field description mentions ISO 8601 format

---

### T03: Add due_at to TaskUpdateRequest Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `due_at: Optional[datetime]` field to TaskUpdateRequest
- Field is optional - omitting preserves existing value
- Setting to null clears the due date
- Add description explaining null vs omit behavior

**Affected Files**:
- `backend/schemas.py` (modify)

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskUpdateRequest schema shows due_at as optional datetime

**Acceptance Criteria**:
- [x] TaskUpdateRequest includes optional `due_at` field
- [x] Field description explains null behavior (clears due date)

---

### T04: Add due_at to TaskResponse Schema

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T01

**Description**:
- Add `due_at: Optional[datetime]` field to TaskResponse
- Field returns ISO 8601 datetime string or null
- Ensure `from_attributes = True` config serializes datetime correctly
- Add description for API documentation

**Affected Files**:
- `backend/schemas.py` (modify)

**Test Steps**:
1. Check Swagger docs at `/docs`
2. Verify TaskResponse schema shows due_at as nullable datetime
3. Verify example response shows ISO 8601 format

**Acceptance Criteria**:
- [x] TaskResponse includes `due_at: Optional[datetime]`
- [x] Field serializes to ISO 8601 string in JSON responses

---

## Phase 2: Backend Route Updates

### T05: Update create_task to Accept due_at

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T02

**Description**:
- Update `create_task()` route to read `due_at` from request
- Pass `due_at` to Task constructor
- Value stored as-is (Pydantic handles datetime parsing)
- No validation beyond datetime format (past dates allowed)

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Test Steps**:
1. POST to `/api/{user_id}/tasks` with:
   ```json
   {"title": "Test", "due_at": "2026-01-20T17:00:00Z"}
   ```
2. Verify response includes due_at field
3. POST without due_at - verify task created with due_at: null

**Acceptance Criteria**:
- [x] Task created with due_at when provided
- [x] Task created with due_at: null when not provided
- [x] Invalid datetime format returns 422 validation error

---

### T06: Update update_task to Handle due_at

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T03

**Description**:
- Update `update_task()` route to handle `due_at` field
- If `due_at` is provided (including null), update the field
- If `due_at` is omitted from request, preserve existing value
- Handle explicit null to clear due date

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Test Steps**:
1. PUT to update task with `{"due_at": "2026-01-25T09:00:00Z"}` - verify due_at updated
2. PUT to update task with `{"due_at": null}` - verify due_at cleared
3. PUT with only `{"title": "New"}` - verify due_at unchanged

**Acceptance Criteria**:
- [x] due_at updates when provided with valid datetime
- [x] due_at clears when set to null
- [x] due_at preserved when field omitted from request

---

### T07: Update list_tasks with Urgency Sorting

**Priority**: P1 (Critical)
**Effort**: Medium
**Dependencies**: T01

**Description**:
- Update `list_tasks()` to sort tasks by urgency
- Sort order: overdue first → upcoming by due_at ASC → tasks without due date
- Use SQLAlchemy `case()` for conditional ordering
- Use `nullslast()` to place undated tasks at bottom
- Preserve created_at DESC as secondary sort

**Affected Files**:
- `backend/routes/tasks.py` (modify)

**Implementation**:
```python
from sqlalchemy import case, func

# Replace existing order_by with:
query = query.order_by(
    case(
        (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
        else_=1
    ),
    Task.due_at.asc().nullslast(),
    Task.created_at.desc()
)
```

**Test Steps**:
1. Create 3 tasks: one overdue, one due tomorrow, one without due date
2. GET `/api/{user_id}/tasks`
3. Verify order: overdue → tomorrow → no date

**Acceptance Criteria**:
- [x] Overdue tasks appear first
- [x] Upcoming tasks sorted by due_at ascending
- [x] Tasks without due date appear last
- [x] Within undated tasks, newest appears first

---

## Phase 3: Frontend Dependencies

### T08: Add Date Library Dependencies

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: None

**Description**:
- Add `date-fns` for date formatting and comparisons
- Add `react-datepicker` for calendar UI component
- Add `@types/react-datepicker` for TypeScript support
- Run npm install to update package-lock.json

**Affected Files**:
- `frontend/package.json` (modify)

**Dependencies to Add**:
```json
{
  "dependencies": {
    "date-fns": "^3.6.0",
    "react-datepicker": "^6.9.0"
  },
  "devDependencies": {
    "@types/react-datepicker": "^6.2.0"
  }
}
```

**Test Steps**:
1. Run `cd frontend && npm install`
2. Verify no npm errors
3. Run `npm run build` to verify compilation

**Acceptance Criteria**:
- [x] Dependencies added to package.json
- [x] npm install succeeds (with --legacy-peer-deps for React 19 compatibility)
- [x] No TypeScript errors

---

### T09: Add due_at to Task Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T04

**Description**:
- Add `due_at: string | null` to Task interface
- Field contains ISO 8601 datetime string or null
- Matches backend TaskResponse schema

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check Task interface includes due_at field

**Acceptance Criteria**:
- [x] Task interface includes `due_at: string | null`
- [x] No TypeScript compilation errors

---

### T10: Add due_at to TaskCreateRequest Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T02

**Description**:
- Add `due_at?: string` to TaskCreateRequest interface
- Field is optional (undefined = no due date)
- Value is ISO 8601 datetime string

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check TaskCreateRequest interface includes due_at field

**Acceptance Criteria**:
- [x] TaskCreateRequest includes optional `due_at?: string`
- [x] No TypeScript compilation errors

---

### T11: Add due_at to TaskUpdateRequest Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T03

**Description**:
- Add `due_at?: string | null` to TaskUpdateRequest interface
- undefined = don't change, null = clear, string = set new value
- Matches backend schema behavior

**Affected Files**:
- `frontend/lib/types.ts` (modify)

**Test Steps**:
1. Verify TypeScript compiles without errors
2. Check TaskUpdateRequest interface includes due_at field

**Acceptance Criteria**:
- [x] TaskUpdateRequest includes `due_at?: string | null`
- [x] No TypeScript compilation errors

---

## Phase 4: Frontend Utilities

### T12: Create Date Utility Functions

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T08

**Description**:
- Create new file `frontend/lib/dateUtils.ts`
- Implement `formatDueDate()` function for relative time display
- Define `DueDateDisplay` interface for return type
- Handle all cases: overdue, today, tomorrow, future, far future, null

**Affected Files**:
- `frontend/lib/dateUtils.ts` (create)

**Implementation**:
```typescript
import { format, isToday, isTomorrow, isPast, differenceInDays, differenceInHours } from 'date-fns';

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

  // Overdue (past and not today)
  if (isPast(date) && !isToday(date)) {
    const days = differenceInDays(now, date);
    const text = days === 0
      ? `Overdue ${differenceInHours(now, date)} hours`
      : `Overdue ${days} day${days !== 1 ? 's' : ''}`;
    return { text, colorClass: 'text-red-600', bgClass: 'bg-red-50', isOverdue: true };
  }

  // Today
  if (isToday(date)) {
    return {
      text: `Today at ${format(date, 'h:mm a')}`,
      colorClass: 'text-amber-600',
      bgClass: 'bg-amber-50',
      isOverdue: false
    };
  }

  // Tomorrow
  if (isTomorrow(date)) {
    return {
      text: `Tomorrow at ${format(date, 'h:mm a')}`,
      colorClass: 'text-blue-600',
      bgClass: 'bg-blue-50',
      isOverdue: false
    };
  }

  // Future
  const days = differenceInDays(date, now);
  if (days <= 30) {
    return {
      text: `In ${days} days`,
      colorClass: 'text-gray-500',
      bgClass: '',
      isOverdue: false
    };
  }

  // Far future (>30 days)
  return {
    text: format(date, 'MMM d'),
    colorClass: 'text-gray-500',
    bgClass: '',
    isOverdue: false
  };
}
```

**Test Steps**:
1. Import formatDueDate in a test component
2. Test with overdue date - verify red styling
3. Test with today's date - verify amber styling
4. Test with null - verify returns null

**Acceptance Criteria**:
- [x] formatDueDate returns correct text for each scenario
- [x] Color classes match design spec
- [x] Null input returns null (not an error)

---

### T13: Export DueDateDisplay Interface

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T12

**Description**:
- Ensure DueDateDisplay interface is exported
- Add JSDoc comments for documentation
- Export from dateUtils.ts

**Affected Files**:
- `frontend/lib/dateUtils.ts` (modify - already created in T12)

**Test Steps**:
1. Import DueDateDisplay in another file
2. Verify TypeScript recognizes the interface

**Acceptance Criteria**:
- [x] DueDateDisplay interface is exported
- [x] Interface can be imported in other files

---

## Phase 5: Frontend Components

### T14: Create DateTimePicker Component

**Priority**: P1 (Critical)
**Effort**: Medium
**Dependencies**: T08

**Description**:
- Create new component `frontend/components/DateTimePicker.tsx`
- Wrapper around react-datepicker with Tailwind styling
- Include time selection (15-minute intervals)
- Support clearing the date (isClearable)
- Mobile-friendly with portal mode

**Affected Files**:
- `frontend/components/DateTimePicker.tsx` (create)

**Implementation**:
```typescript
'use client';

import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';

interface DateTimePickerProps {
  selected: Date | null;
  onChange: (date: Date | null) => void;
  placeholder?: string;
  disabled?: boolean;
}

export default function DateTimePicker({
  selected,
  onChange,
  placeholder = 'Select due date',
  disabled = false
}: DateTimePickerProps) {
  return (
    <DatePicker
      selected={selected}
      onChange={onChange}
      showTimeSelect
      timeFormat="HH:mm"
      timeIntervals={15}
      dateFormat="MMM d, yyyy h:mm aa"
      placeholderText={placeholder}
      isClearable
      disabled={disabled}
      className="input-field w-full"
      wrapperClassName="w-full"
      calendarClassName="shadow-lg"
      withPortal={typeof window !== 'undefined' && window.innerWidth < 640}
    />
  );
}
```

**Test Steps**:
1. Render DateTimePicker in a page
2. Click to open calendar - verify calendar appears
3. Select date and time - verify onChange called
4. Click clear button - verify date cleared
5. Test on mobile viewport (375px) - verify portal mode

**Acceptance Criteria**:
- [x] Calendar opens on click/focus
- [x] Time selection shows 15-minute intervals
- [x] Clear button removes selected date
- [x] Styling matches app design (input-field class)
- [x] Portal mode activates on mobile

---

### T15: Create DueDateBadge Component

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T12

**Description**:
- Create new component `frontend/components/DueDateBadge.tsx`
- Display relative time with color-coded badge
- Use formatDueDate utility function
- Return null if no due date (hides badge)

**Affected Files**:
- `frontend/components/DueDateBadge.tsx` (create)

**Implementation**:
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
    <span
      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-medium ${display.colorClass} ${display.bgClass}`}
    >
      <svg className="w-3 h-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
          d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      {display.text}
    </span>
  );
}
```

**Test Steps**:
1. Render DueDateBadge with overdue date - verify red badge
2. Render with today's date - verify amber badge
3. Render with tomorrow's date - verify blue badge
4. Render with null - verify nothing renders

**Acceptance Criteria**:
- [x] Badge shows correct text for each date scenario
- [x] Badge uses correct color classes
- [x] Badge includes clock icon
- [x] Null dueAt renders nothing (not empty element)

---

### T16: Add DateTimePicker to TaskForm

**Priority**: P1 (Critical)
**Effort**: Medium
**Dependencies**: T14, T10, T11

**Description**:
- Update TaskForm.tsx to include DateTimePicker
- Add dueAt state (Date | null) for picker
- Pre-fill dueAt when editing existing task
- Convert Date to ISO string on form submit
- Add label and field between description and buttons

**Affected Files**:
- `frontend/components/TaskForm.tsx` (modify)

**Changes**:
1. Import DateTimePicker component
2. Add `dueAt` state with useState
3. Initialize from `task.due_at` in edit mode
4. Add DateTimePicker field after description
5. Include `due_at: dueAt?.toISOString()` in submit data

**Test Steps**:
1. Open Add Task form - verify date picker field appears
2. Select date - verify date picker shows selected value
3. Submit - verify API receives due_at
4. Edit task with due date - verify picker pre-filled
5. Edit task without due date - verify picker empty

**Acceptance Criteria**:
- [x] DateTimePicker renders in form
- [x] Selected date converts to ISO string on submit
- [x] Edit mode pre-fills existing due date
- [x] Form submits successfully with/without due date

---

### T17: Add DueDateBadge to TaskItem

**Priority**: P1 (Critical)
**Effort**: Low
**Dependencies**: T15, T09

**Description**:
- Update TaskItem.tsx to display DueDateBadge
- Show badge below description (or title if no description)
- Badge only renders if task has due_at value
- Position badge in task content area

**Affected Files**:
- `frontend/components/TaskItem.tsx` (modify)

**Changes**:
1. Import DueDateBadge component
2. Add DueDateBadge below description text
3. Pass `task.due_at` as prop

**Test Steps**:
1. View task with due date - verify badge displays
2. View task without due date - verify no badge
3. Verify badge colors match date status

**Acceptance Criteria**:
- [x] DueDateBadge renders for tasks with due_at
- [x] Badge hidden for tasks without due_at
- [x] Badge position is below description

---

## Phase 6: Styling & Polish

### T18: Add Visual Distinction for Overdue Tasks

**Priority**: P2 (Important)
**Effort**: Low
**Dependencies**: T17, T12

**Description**:
- Update TaskItem to add visual distinction for overdue tasks
- Add red left border for overdue tasks
- Use formatDueDate to check isOverdue
- Apply styling to task card container

**Affected Files**:
- `frontend/components/TaskItem.tsx` (modify)

**Changes**:
1. Import `formatDueDate` from dateUtils
2. Check `formatDueDate(task.due_at)?.isOverdue`
3. Add conditional class `border-l-4 border-red-500` when overdue

**Test Steps**:
1. Create overdue task - verify red left border appears
2. Create task due today - verify no red border
3. Create task without due date - verify no red border

**Acceptance Criteria**:
- [x] Overdue tasks have red left border
- [x] Non-overdue tasks have no special border
- [x] Styling doesn't affect layout

---

### T19: Add React-Datepicker CSS Overrides

**Priority**: P2 (Important)
**Effort**: Low
**Dependencies**: T14

**Description**:
- Add CSS to style react-datepicker to match app design
- Import datepicker CSS in globals.css or component
- Override default styles with Tailwind-compatible values
- Ensure calendar popover has proper z-index and shadow

**Affected Files**:
- `frontend/app/globals.css` (modify)
- OR `frontend/components/DateTimePicker.tsx` (modify)

**CSS Overrides** (if needed):
```css
/* React DatePicker Tailwind Overrides */
.react-datepicker {
  @apply font-sans border border-gray-200 rounded-lg shadow-lg;
}

.react-datepicker__header {
  @apply bg-gray-50 border-b border-gray-200;
}

.react-datepicker__day--selected {
  @apply bg-blue-500 hover:bg-blue-600;
}

.react-datepicker__time-container {
  @apply border-l border-gray-200;
}
```

**Test Steps**:
1. Open date picker - verify styling matches app
2. Check calendar header, days, time list styling
3. Test on mobile - verify no visual issues

**Acceptance Criteria**:
- [x] Date picker matches app's visual style
- [x] Calendar has proper shadow and borders
- [x] Time selector is readable and usable

---

## Phase 7: Integration Testing

### T20: Test Create Task with Due Date

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T16

**Description**:
- Manual test: Create a new task with due date
- Verify task appears in list with due date badge
- Verify due date persists after page refresh

**Test Steps**:
1. Click "Add Task" button
2. Enter title: "Test task with due date"
3. Select due date: tomorrow at 3:00 PM
4. Click "Add Task"
5. Verify task appears with "Tomorrow at 3:00 PM" badge
6. Refresh page - verify badge still shows

**Acceptance Criteria**:
- [ ] Task created successfully with due date
- [ ] Badge displays correct relative time
- [ ] Due date persists after refresh

---

### T21: Test Create Task without Due Date

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T16

**Description**:
- Manual test: Create a new task without due date
- Verify task appears without due date badge
- Verify existing functionality unchanged

**Test Steps**:
1. Click "Add Task" button
2. Enter title: "Test task no due date"
3. Leave due date field empty
4. Click "Add Task"
5. Verify task appears without any badge

**Acceptance Criteria**:
- [ ] Task created successfully without due date
- [ ] No due date badge displayed
- [ ] Task functions normally (edit, complete, delete)

---

### T22: Test Edit Task to Add Due Date

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T16, T17

**Description**:
- Manual test: Edit existing task to add due date
- Verify due date badge appears after save
- Verify other task data unchanged

**Test Steps**:
1. Find task without due date
2. Click Edit button
3. Select due date using picker
4. Click "Save Changes"
5. Verify badge now appears on task

**Acceptance Criteria**:
- [ ] Due date added successfully via edit
- [ ] Badge displays after save
- [ ] Title and description unchanged

---

### T23: Test Edit Task to Remove Due Date

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T16, T17

**Description**:
- Manual test: Edit task to remove existing due date
- Verify due date badge disappears after save
- Verify clear button works in picker

**Test Steps**:
1. Find task with due date
2. Click Edit button
3. Click clear (X) button on date picker
4. Click "Save Changes"
5. Verify badge no longer appears

**Acceptance Criteria**:
- [ ] Due date removed successfully
- [ ] Badge disappears after save
- [ ] Task still functions normally

---

### T24: Test Task Sort Order

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T07

**Description**:
- Manual test: Verify tasks sort by urgency
- Create tasks with various due dates
- Verify sort order: overdue → today → tomorrow → future → no date

**Test Steps**:
1. Create task with due date in past (overdue)
2. Create task with due date today
3. Create task with due date next week
4. Create task without due date
5. Refresh page
6. Verify order: overdue first, then today, then next week, then no date

**Acceptance Criteria**:
- [ ] Overdue tasks appear first
- [ ] Upcoming tasks sorted by date ascending
- [ ] Tasks without due date appear last

---

### T25: Test Color Coding Accuracy

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T15

**Description**:
- Manual test: Verify color coding for each status
- Check overdue (red), today (amber), tomorrow (blue), future (gray)

**Test Steps**:
1. View task due yesterday - verify red badge
2. View task due today - verify amber badge
3. View task due tomorrow - verify blue badge
4. View task due next week - verify gray text
5. View task without due date - verify no badge

**Acceptance Criteria**:
- [ ] Overdue = red (text-red-600)
- [ ] Today = amber (text-amber-600)
- [ ] Tomorrow = blue (text-blue-600)
- [ ] Future = gray (text-gray-500)

---

### T26: Test Mobile Responsiveness

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T14

**Description**:
- Manual test: Verify date picker works on mobile
- Test at 375px viewport width
- Verify no horizontal scroll caused by picker

**Test Steps**:
1. Open browser dev tools, set viewport to 375px width
2. Open Add Task form
3. Click date field
4. Verify picker opens as bottom sheet (portal mode)
5. Select date and time
6. Verify no horizontal scrolling on page

**Acceptance Criteria**:
- [ ] Date picker usable at 375px width
- [ ] Portal mode activates on mobile
- [ ] No layout issues or horizontal scroll

---

### T27: Test Completed Task with Due Date

**Priority**: P3 (Nice-to-have)
**Effort**: Low
**Dependencies**: T17, T18

**Description**:
- Manual test: Verify completed tasks with due dates display correctly
- Badge should show with muted styling when task completed
- Overdue styling should be less prominent on completed tasks

**Test Steps**:
1. Create task with due date
2. Mark task as complete (click checkbox)
3. Verify badge still displays
4. Verify task has completed styling (strikethrough, opacity)
5. Mark overdue task as complete
6. Verify red border is muted

**Acceptance Criteria**:
- [ ] Completed tasks still show due date badge
- [ ] Badge styling consistent with completed state
- [ ] Overdue border muted on completed tasks

---

## Migration Notes

### Database Migration (Neon PostgreSQL)

**Automatic (Development)**:
SQLModel's `create_all()` will automatically add the new column when the backend starts. No manual migration required for development.

**Manual (Production)**:
If automatic migration fails or for production deployments:

```sql
-- Add due_at column
ALTER TABLE tasks ADD COLUMN due_at TIMESTAMPTZ NULL;

-- Add index for sorting performance
CREATE INDEX idx_tasks_due_at ON tasks(due_at);
```

### Backward Compatibility

- Existing tasks remain unchanged (due_at = NULL)
- All existing API calls continue to work
- Frontend gracefully handles tasks without due dates

---

## Execution Order

For optimal implementation flow, execute tasks in this order:

1. **Backend first** (T01-T07): Schema and API changes
2. **Frontend dependencies** (T08-T11): Install packages, update types
3. **Frontend utilities** (T12-T13): Date formatting functions
4. **Frontend components** (T14-T17): UI components
5. **Polish** (T18-T19): Visual enhancements
6. **Testing** (T20-T27): Verification

Run `/sp.implement T01-T04` to start with backend schema updates.

---

## Quick Reference

| Phase | Command | Tasks |
|-------|---------|-------|
| 1 | `/sp.implement T01-T04` | Backend schema |
| 2 | `/sp.implement T05-T07` | Backend routes |
| 3 | `/sp.implement T08-T11` | Frontend deps/types |
| 4 | `/sp.implement T12-T13` | Date utilities |
| 5 | `/sp.implement T14-T17` | UI components |
| 6 | `/sp.implement T18-T19` | Styling polish |
| 7 | Manual testing | T20-T27 |
