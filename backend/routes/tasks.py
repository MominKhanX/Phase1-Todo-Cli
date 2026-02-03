"""
Task CRUD routes with JWT authentication and user isolation.

Endpoints:
- GET    /api/{user_id}/tasks              - List all tasks (newest first)
- POST   /api/{user_id}/tasks              - Create new task
- GET    /api/{user_id}/tasks/{task_id}    - Get single task
- PUT    /api/{user_id}/tasks/{task_id}    - Update task
- DELETE /api/{user_id}/tasks/{task_id}    - Delete task
- PATCH  /api/{user_id}/tasks/{task_id}/complete - Toggle completion
"""

from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select
from sqlalchemy import case, func

from models import User, Task
from schemas import (
    TaskCreateRequest,
    TaskUpdateRequest,
    TaskResponse,
    MessageResponse,
)
from dependencies import get_db, get_current_user, verify_user_access

router = APIRouter(prefix="/api", tags=["Tasks"])


@router.get(
    "/{user_id}/tasks",
    response_model=List[TaskResponse],
    summary="List user's tasks",
    description="Get all tasks for authenticated user, sorted by priority (P1 first), then urgency (overdue first, then upcoming, then undated)",
)
async def list_tasks(
    user_id: str,
    status_filter: Optional[str] = Query(
        default="all",
        alias="status",
        description="Filter by completion status: all, pending, completed"
    ),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> List[TaskResponse]:
    """
    List all tasks for the authenticated user.

    - Verifies user_id matches authenticated user
    - Returns tasks sorted by:
      1. Priority (P1/1 before P4/4)
      2. Within same priority: overdue tasks (due_at < now) first
      3. Then upcoming tasks by due_at ascending
      4. Tasks without due date last within their priority (by created_at descending)
    - Optional filter by completion status
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Build query
    query = select(Task).where(Task.user_id == current_user.id)

    # Apply status filter
    if status_filter == "pending":
        query = query.where(Task.completed == False)
    elif status_filter == "completed":
        query = query.where(Task.completed == True)

    # Sort by priority first, then urgency: P1 first, then overdue, then upcoming, then undated
    query = query.order_by(
        Task.priority.asc(),  # Priority first: P1 (1) before P4 (4)
        case(
            (Task.due_at.isnot(None) & (Task.due_at < func.now()), 0),
            else_=1
        ),
        Task.due_at.asc().nullslast(),
        Task.created_at.desc()
    )

    tasks = db.exec(query).all()

    return [TaskResponse.model_validate(task) for task in tasks]


@router.post(
    "/{user_id}/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create task",
    description="Create a new task for authenticated user",
)
async def create_task(
    user_id: str,
    request: TaskCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Create a new task for the authenticated user.

    - Verifies user_id matches authenticated user
    - Sets user_id from JWT token (not request body)
    - Returns created task with timestamps
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Create task with user_id from token
    task = Task(
        user_id=current_user.id,
        title=request.title,
        description=request.description,
        due_at=request.due_at,
        priority=request.priority,
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)


@router.get(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Get task details",
    description="Get a single task by ID",
)
async def get_task(
    user_id: str,
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Get a single task by ID.

    - Verifies user_id matches authenticated user
    - Returns 404 if task not found or belongs to different user
      (404 instead of 403 for security - prevents enumeration)
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Find task (must belong to current user)
    task = db.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return TaskResponse.model_validate(task)


@router.put(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Update task",
    description="Update task title and/or description",
)
async def update_task(
    user_id: str,
    task_id: int,
    request: TaskUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Update a task's title and/or description.

    - Verifies user_id matches authenticated user
    - Only updates fields that are provided
    - Updates updated_at timestamp
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Find task (must belong to current user)
    task = db.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update fields if provided
    if request.title is not None:
        task.title = request.title
    if request.description is not None:
        task.description = request.description

    # Handle due_at update (check model_fields_set to distinguish None from omitted)
    if "due_at" in request.model_fields_set:
        task.due_at = request.due_at

    # Handle priority update (check model_fields_set to distinguish None from omitted)
    if "priority" in request.model_fields_set:
        task.priority = request.priority

    # Update timestamp
    task.updated_at = datetime.utcnow()

    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)


@router.delete(
    "/{user_id}/tasks/{task_id}",
    response_model=MessageResponse,
    summary="Delete task",
    description="Permanently delete a task",
)
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> MessageResponse:
    """
    Permanently delete a task.

    - Verifies user_id matches authenticated user
    - Hard delete (no soft delete in Phase II)
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Find task (must belong to current user)
    task = db.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return MessageResponse(message="Task deleted")


@router.patch(
    "/{user_id}/tasks/{task_id}/complete",
    response_model=TaskResponse,
    summary="Toggle task completion",
    description="Toggle the completion status of a task",
)
async def toggle_complete(
    user_id: str,
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Toggle a task's completion status.

    - pending -> completed (completed=true)
    - completed -> pending (completed=false)
    - Updates updated_at timestamp
    """
    # Verify user access
    verify_user_access(user_id, current_user)

    # Find task (must belong to current user)
    task = db.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Toggle completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    db.add(task)
    db.commit()
    db.refresh(task)

    return TaskResponse.model_validate(task)
