# Backend Development Guide

## Project Structure

```
backend/
├── main.py           # FastAPI app entry point, CORS, routers
├── models.py         # SQLModel database models (User, Task)
├── database.py       # Neon PostgreSQL connection, session management
├── auth.py           # JWT utilities, password hashing
├── schemas.py        # Pydantic request/response models
├── dependencies.py   # FastAPI dependencies (get_db, get_current_user)
├── routes/
│   ├── auth.py       # POST /api/auth/register, /api/auth/login
│   └── tasks.py      # CRUD endpoints for tasks
├── middleware/
│   └── logging.py    # Request logging middleware
├── requirements.txt  # Python dependencies
└── .env.example      # Environment variables template
```

## Running Locally

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # Edit with your Neon credentials
uvicorn main:app --reload --port 8000
```

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Key Patterns

### User Isolation
All task queries MUST filter by `user_id` from the verified JWT token:
```python
tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
```

### JWT Authentication
Protected routes use the `get_current_user` dependency:
```python
@router.get("/tasks")
async def list_tasks(current_user: User = Depends(get_current_user)):
    ...
```

### Error Handling
Use HTTPException with consistent format:
```python
raise HTTPException(status_code=400, detail="Error message")
```

## Environment Variables

- `DATABASE_URL`: Neon PostgreSQL connection string (with ?sslmode=require)
- `BETTER_AUTH_SECRET`: JWT signing secret (min 32 chars)
- `JWT_ALGORITHM`: HS256 (default)
- `JWT_EXPIRATION_DAYS`: 7 (default)
- `FRONTEND_URL`: CORS allowed origin
