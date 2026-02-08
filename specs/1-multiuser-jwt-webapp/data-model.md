# Data Model: Multi-User Todo Web Application

**Feature Branch**: `1-multiuser-jwt-webapp`
**Date**: 2026-01-06
**Database**: Neon Serverless PostgreSQL

## Entity Relationship Diagram

```
┌─────────────────────┐       ┌─────────────────────────────┐
│       users         │       │           tasks             │
├─────────────────────┤       ├─────────────────────────────┤
│ id (PK, VARCHAR)    │──┐    │ id (PK, SERIAL)             │
│ email (UNIQUE)      │  │    │ user_id (FK) ───────────────┘
│ name                │  │    │ title                       │
│ password_hash       │  │    │ description                 │
│ created_at          │  └───>│ completed                   │
│ updated_at          │       │ created_at                  │
└─────────────────────┘       │ updated_at                  │
                              └─────────────────────────────┘

Relationship: users (1) ──< tasks (many)
Cascade: DELETE user → DELETE all user's tasks
```

## Entities

### User

Represents a registered user of the application.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | VARCHAR(255) | PRIMARY KEY | Unique identifier (UUID format: "user_abc123") |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User's email address (lowercase, validated format) |
| name | VARCHAR(100) | NOT NULL | User's display name (1-100 characters) |
| password_hash | VARCHAR(255) | NOT NULL | Bcrypt hash of password (never exposed in API) |
| created_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Account creation timestamp (UTC) |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Last modification timestamp (UTC) |

**Validation Rules**:
- email: Valid email format (Pydantic EmailStr), case-insensitive lookup
- name: 1-100 characters, trimmed whitespace
- password: Minimum 8 characters before hashing, bcrypt cost factor 12

**State Transitions**: None (users don't have states in Phase II)

### Task

Represents a todo item belonging to a user.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | SERIAL | PRIMARY KEY | Auto-incrementing integer identifier |
| user_id | VARCHAR(255) | FOREIGN KEY → users.id, NOT NULL | Owner of the task |
| title | VARCHAR(200) | NOT NULL | Task title (1-200 characters, trimmed) |
| description | TEXT | NULLABLE | Optional task description (max 1000 characters) |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Completion status |
| created_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Task creation timestamp (UTC) |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Last modification timestamp (UTC) |

**Validation Rules**:
- title: 1-200 characters, required, trimmed whitespace
- description: 0-1000 characters, optional
- user_id: Must match authenticated user's ID from JWT token

**State Transitions**:
```
              toggle
    ┌───────────────────┐
    │                   │
    ▼                   │
[pending] ◄────────► [completed]
    │                   │
    │                   │
    └─────┬─────────────┘
          │ delete
          ▼
      [deleted]
```

## Indexes

| Table | Index Name | Columns | Type | Purpose |
|-------|------------|---------|------|---------|
| users | idx_users_email | email | UNIQUE | Fast email lookup during login |
| tasks | idx_tasks_user_id | user_id | B-TREE | Filter tasks by owner (critical for isolation) |
| tasks | idx_tasks_completed | completed | B-TREE | Filter by completion status |
| tasks | idx_tasks_created_at | created_at | B-TREE | Order by creation date (newest first) |

## Constraints

### Referential Integrity
```sql
ALTER TABLE tasks
ADD CONSTRAINT fk_tasks_user_id
FOREIGN KEY (user_id) REFERENCES users(id)
ON DELETE CASCADE;
```

### Check Constraints
```sql
-- Title length validation
ALTER TABLE tasks
ADD CONSTRAINT chk_title_length
CHECK (LENGTH(title) BETWEEN 1 AND 200);

-- Description length validation
ALTER TABLE tasks
ADD CONSTRAINT chk_description_length
CHECK (description IS NULL OR LENGTH(description) <= 1000);

-- Name length validation
ALTER TABLE users
ADD CONSTRAINT chk_name_length
CHECK (LENGTH(name) BETWEEN 1 AND 100);
```

## SQLModel Definitions

### User Model (backend/models.py)

```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: str = Field(primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str = Field(max_length=100)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

### Task Model (backend/models.py)

```python
class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

## TypeScript Interfaces (frontend/lib/types.ts)

```typescript
interface User {
  id: string;
  email: string;
  name: string;
  created_at: string; // ISO 8601 timestamp
  updated_at: string;
}

interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string; // ISO 8601 timestamp
  updated_at: string;
}

// API Request/Response types
interface LoginRequest {
  email: string;
  password: string;
}

interface LoginResponse {
  access_token: string;
  token_type: "bearer";
  user_id: string;
}

interface RegisterRequest {
  email: string;
  password: string;
  name: string;
}

interface RegisterResponse {
  user_id: string;
  email: string;
  name: string;
}

interface TaskCreateRequest {
  title: string;
  description?: string;
}

interface TaskUpdateRequest {
  title?: string;
  description?: string;
}

interface ErrorResponse {
  detail: string;
}
```

## Query Patterns

### User Isolation (CRITICAL)

All task queries MUST include user_id filter from verified JWT token:

```python
# CORRECT: Filter by authenticated user_id from token
async def get_tasks(user_id: str, db: Session):
    return db.query(Task).filter(Task.user_id == user_id).all()

# WRONG: Trust user_id from URL without verification
async def get_tasks(user_id_from_url: str, db: Session):
    # SECURITY VULNERABILITY - never do this!
    return db.query(Task).filter(Task.user_id == user_id_from_url).all()
```

### Task List (Newest First)

```python
async def get_tasks(user_id: str, db: Session):
    return db.query(Task)\
        .filter(Task.user_id == user_id)\
        .order_by(Task.created_at.desc())\
        .all()
```

### Task Ownership Verification

```python
async def verify_task_ownership(task_id: int, user_id: str, db: Session) -> Task:
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id  # Both conditions required
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task
```

## Migration Strategy

Since this is a greenfield project with Neon PostgreSQL:

1. **Initial Setup**: SQLModel `create_all()` on application startup
2. **Schema Changes**: Recreate tables during development (acceptable for hackathon)
3. **Production**: Alembic migrations (optional for Phase II, recommended for Phase III+)

```python
# database.py
from sqlmodel import SQLModel, create_engine

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, pool_size=5, max_overflow=10)

def init_db():
    SQLModel.metadata.create_all(engine)
```

## Data Retention

- **User data**: Retained until account deletion
- **Task data**: Retained until task deletion or user deletion (cascade)
- **Soft deletes**: Not implemented in Phase II (hard delete only)
- **Backups**: Handled by Neon (automatic daily backups on free tier)
