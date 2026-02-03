"""
Pydantic schemas for API request/response validation.

Defines all request and response models per openapi.yaml specification.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


# =============================================================================
# Authentication Schemas
# =============================================================================

class RegisterRequest(BaseModel):
    """Request body for user registration."""
    email: EmailStr = Field(..., description="Valid email address")
    password: str = Field(..., min_length=8, description="Password (minimum 8 characters)")
    name: str = Field(..., min_length=1, max_length=100, description="User's display name")


class RegisterResponse(BaseModel):
    """Response body for successful registration."""
    user_id: str = Field(..., description="Generated user ID")
    email: str = Field(..., description="Registered email address")
    name: str = Field(..., description="User's display name")


class LoginRequest(BaseModel):
    """Request body for user login."""
    email: EmailStr = Field(..., description="Email address")
    password: str = Field(..., description="Password")


class LoginResponse(BaseModel):
    """Response body for successful login."""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type (always 'bearer')")
    user_id: str = Field(..., description="Authenticated user's ID")


# =============================================================================
# Task Schemas
# =============================================================================

class TaskCreateRequest(BaseModel):
    """Request body for creating a new task."""
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Task title (required, 1-200 characters)"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=1000,
        description="Optional task description (max 1000 characters)"
    )
    due_at: Optional[datetime] = Field(
        default=None,
        description="Optional due date/time (ISO 8601 format, stored as UTC)"
    )
    priority: Optional[int] = Field(
        default=4,
        ge=1,
        le=4,
        description="Task priority (1=highest/P1, 4=lowest/P4)"
    )


class TaskUpdateRequest(BaseModel):
    """Request body for updating an existing task."""
    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="Updated title"
    )
    description: Optional[str] = Field(
        default=None,
        max_length=1000,
        description="Updated description"
    )
    due_at: Optional[datetime] = Field(
        default=None,
        description="Updated due date/time (ISO 8601 format, null to clear)"
    )
    priority: Optional[int] = Field(
        default=None,
        ge=1,
        le=4,
        description="Updated priority (1-4, omit to preserve existing)"
    )


class TaskResponse(BaseModel):
    """Response body for task operations."""
    id: int = Field(..., description="Task ID")
    user_id: str = Field(..., description="Owner's user ID")
    title: str = Field(..., description="Task title")
    description: Optional[str] = Field(default=None, description="Task description")
    completed: bool = Field(..., description="Completion status")
    due_at: Optional[datetime] = Field(default=None, description="Due date/time (UTC)")
    priority: int = Field(default=4, description="Task priority (1=highest/P1, 4=lowest/P4)")
    created_at: datetime = Field(..., description="Creation timestamp (UTC)")
    updated_at: datetime = Field(..., description="Last update timestamp (UTC)")

    class Config:
        from_attributes = True


# =============================================================================
# Common Schemas
# =============================================================================

class ErrorResponse(BaseModel):
    """Standard error response format."""
    detail: str = Field(..., description="Error message")


class MessageResponse(BaseModel):
    """Generic message response."""
    message: str = Field(..., description="Response message")
