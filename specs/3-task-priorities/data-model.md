# Data Model: Task Priorities

**Feature**: 3-task-priorities
**Date**: 2026-01-16

---

## Entity Changes

### Task Entity (Extended)

```
Task
├── id: int (PK, auto-increment)
├── user_id: str (FK → users.id, indexed)
├── title: str (1-200 chars, required)
├── description: str | null (max 1000 chars)
├── completed: bool (default: false, indexed)
├── due_at: datetime | null (UTC, indexed)
├── priority: int | null (1-4, default: 4, indexed) ← NEW
├── created_at: datetime (UTC)
└── updated_at: datetime (UTC)
```

### Priority Field Specification

| Property | Value |
|----------|-------|
| Type | Optional[int] |
| Range | 1-4 (validated) |
| Default | 4 (lowest priority) |
| Index | Yes (for sorting) |
| Nullable | Yes (treated as 4) |

### Priority Values

| Value | Label | Meaning | Color |
|-------|-------|---------|-------|
| 1 | P1 | Critical/Urgent | Red |
| 2 | P2 | High | Orange |
| 3 | P3 | Medium | Blue |
| 4 | P4 | Low (default) | Gray |

---

## Schema Changes

### TaskCreateRequest

```python
class TaskCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    due_at: Optional[datetime] = Field(default=None)
    priority: Optional[int] = Field(default=4, ge=1, le=4)  # NEW
```

### TaskUpdateRequest

```python
class TaskUpdateRequest(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    due_at: Optional[datetime] = Field(default=None)
    priority: Optional[int] = Field(default=None, ge=1, le=4)  # NEW
```

### TaskResponse

```python
class TaskResponse(BaseModel):
    id: int
    user_id: str
    title: str
    description: Optional[str]
    completed: bool
    due_at: Optional[datetime]
    priority: int  # NEW - always present (defaults to 4)
    created_at: datetime
    updated_at: datetime
```

---

## Database Migration

### Auto-Migration (Development)

SQLModel's `create_all()` will automatically add the column:

```python
# In models.py
priority: Optional[int] = Field(default=4, ge=1, le=4, index=True)
```

### Manual Migration (Production Backup)

```sql
-- Add priority column with default
ALTER TABLE tasks
ADD COLUMN priority INTEGER DEFAULT 4;

-- Add index for sorting performance
CREATE INDEX idx_tasks_priority ON tasks(priority);

-- Verify existing tasks have default
UPDATE tasks SET priority = 4 WHERE priority IS NULL;
```

---

## Sort Order Logic

### Priority-First Sorting

```
Sort Order (ascending priority, then urgency, then recency):
1. priority ASC        → P1 (1) before P4 (4)
2. due_at urgency      → Overdue before upcoming
3. due_at ASC NULLS LAST → Earliest due dates first
4. created_at DESC     → Newest first (tiebreaker)
```

### Example Task Order

| Priority | Due Date | Created | Display Order |
|----------|----------|---------|---------------|
| P1 | Yesterday (overdue) | Today | 1st |
| P1 | Tomorrow | Yesterday | 2nd |
| P1 | None | Last week | 3rd |
| P2 | Yesterday (overdue) | Today | 4th |
| P2 | Next week | Today | 5th |
| P4 | None | Today | Last |

---

## TypeScript Interface Changes

### Task Interface

```typescript
export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  due_at: string | null;
  priority: number;  // NEW - 1-4, always present
  created_at: string;
  updated_at: string;
}
```

### TaskCreateRequest Interface

```typescript
export interface TaskCreateRequest {
  title: string;
  description?: string;
  due_at?: string;
  priority?: number;  // NEW - 1-4, defaults to 4
}
```

### TaskUpdateRequest Interface

```typescript
export interface TaskUpdateRequest {
  title?: string;
  description?: string;
  due_at?: string | null;
  priority?: number;  // NEW - 1-4, undefined = don't change
}
```

---

## Backward Compatibility

### Existing Tasks

- All existing tasks will have `priority = NULL` in database
- Backend response will default null to `4` in response
- Frontend treats null/undefined as P4
- No data migration required

### API Compatibility

- Create without priority → defaults to P4
- Update without priority → preserves existing
- Response always includes priority (defaults to 4)

### UI Compatibility

- Tasks without priority show gray P4 badge
- No visual regression for existing tasks
