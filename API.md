# API Documentation

Base URL: `http://localhost:8000` (development) or your Railway URL (production)

## Authentication

All task endpoints require JWT authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Endpoints

### Auth Endpoints

#### POST /api/auth/register

Register a new user account.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "name": "John Doe"
}
```

**Response (201 Created):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Errors:**
- `400 Bad Request` - Invalid email format or password too short
- `400 Bad Request` - Email already registered

---

#### POST /api/auth/login

Login with existing credentials.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

**Errors:**
- `401 Unauthorized` - Invalid email or password

---

### Task Endpoints

All task endpoints require authentication and user isolation is enforced.

#### GET /api/{user_id}/tasks

Get all tasks for the authenticated user.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "created_at": "2026-01-01T12:00:00Z",
    "updated_at": "2026-01-01T12:00:00Z"
  }
]
```

**Errors:**
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id

---

#### POST /api/{user_id}/tasks

Create a new task.

**Request:**
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-01-01T12:00:00Z",
  "updated_at": "2026-01-01T12:00:00Z"
}
```

**Errors:**
- `400 Bad Request` - Title required or too long (max 200 chars)
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id

---

#### GET /api/{user_id}/tasks/{task_id}

Get a single task by ID.

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": false,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-01-01T12:00:00Z",
  "updated_at": "2026-01-01T12:00:00Z"
}
```

**Errors:**
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id
- `404 Not Found` - Task not found

---

#### PUT /api/{user_id}/tasks/{task_id}

Update an existing task.

**Request:**
```json
{
  "title": "Buy groceries (updated)",
  "description": "Milk, eggs, bread, cheese"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Buy groceries (updated)",
  "description": "Milk, eggs, bread, cheese",
  "completed": false,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-01-01T12:00:00Z",
  "updated_at": "2026-01-01T14:00:00Z"
}
```

**Errors:**
- `400 Bad Request` - Invalid request body
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id
- `404 Not Found` - Task not found

---

#### DELETE /api/{user_id}/tasks/{task_id}

Delete a task.

**Response (200 OK):**
```json
{
  "message": "Task deleted"
}
```

**Errors:**
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id
- `404 Not Found` - Task not found

---

#### PATCH /api/{user_id}/tasks/{task_id}/complete

Toggle task completion status.

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "completed": true,
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-01-01T12:00:00Z",
  "updated_at": "2026-01-01T15:00:00Z"
}
```

**Errors:**
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Token user_id doesn't match path user_id
- `404 Not Found` - Task not found

---

## Error Response Format

All errors return a JSON object with a `detail` field:

```json
{
  "detail": "Error message here"
}
```

## Security Notes

1. **User Isolation**: All task queries are filtered by the authenticated user's ID. Users cannot access, modify, or delete other users' tasks.

2. **JWT Expiration**: Tokens expire after 7 days. After expiration, users must log in again.

3. **Password Security**: Passwords are hashed with bcrypt (cost factor 12) before storage. Passwords are never returned in API responses.

4. **CORS**: The API only accepts requests from the configured `FRONTEND_URL`.

## Interactive Documentation

For interactive API testing, visit:
- Swagger UI: `{BASE_URL}/docs`
- ReDoc: `{BASE_URL}/redoc`
