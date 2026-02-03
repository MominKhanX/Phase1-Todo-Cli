"""
FastAPI dependency injection functions.

Provides reusable dependencies for:
- Database session management
- User authentication via JWT
- User isolation verification
"""

from typing import Generator
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session

from database import get_session
from auth import verify_token, get_user_id_from_token
from models import User

# HTTP Bearer token security scheme
security = HTTPBearer()


def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency.

    Yields a SQLModel session that automatically closes after use.
    Use with FastAPI's Depends() for automatic session management.

    Yields:
        Session: Database session for query execution.

    Usage:
        @app.get("/items")
        async def get_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    yield from get_session()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """
    JWT authentication dependency.

    Extracts and verifies JWT token from Authorization header.
    Returns the authenticated User object.

    Args:
        credentials: HTTP Bearer token from Authorization header.
        db: Database session.

    Returns:
        User: Authenticated user object from database.

    Raises:
        HTTPException 401: If token is missing, invalid, or expired.
        HTTPException 401: If user not found in database.

    Usage:
        @app.get("/protected")
        async def protected_route(current_user: User = Depends(get_current_user)):
            return {"user_id": current_user.id}
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Not authenticated",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # Extract token from credentials
    token = credentials.credentials

    # Verify token and extract payload
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Extract user_id from payload
    user_id = payload.get("user_id")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Fetch user from database
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


def verify_user_access(path_user_id: str, current_user: User) -> None:
    """
    Verify that the authenticated user matches the path user_id.

    This function enforces user data isolation by ensuring that
    users can only access their own resources.

    Args:
        path_user_id: User ID from URL path parameter.
        current_user: Authenticated user from JWT token.

    Raises:
        HTTPException 403: If path user_id doesn't match token user_id.

    Usage:
        @app.get("/api/{user_id}/tasks")
        async def get_tasks(
            user_id: str,
            current_user: User = Depends(get_current_user)
        ):
            verify_user_access(user_id, current_user)
            # ... proceed with authorized request
    """
    if path_user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
