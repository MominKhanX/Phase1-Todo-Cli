"""
Authentication routes for user registration and login.

Endpoints:
- POST /api/auth/register - Create new user account
- POST /api/auth/login - Authenticate and receive JWT token
"""

import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from models import User
from schemas import (
    RegisterRequest,
    RegisterResponse,
    LoginRequest,
    LoginResponse,
)
from auth import hash_password, verify_password, create_access_token
from dependencies import get_db

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register new user",
    description="Create a new user account with email, password, and name",
)
async def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
) -> RegisterResponse:
    """
    Register a new user.

    - Validates email uniqueness
    - Hashes password with bcrypt
    - Creates user with generated UUID

    Returns user_id, email, and name on success.
    """
    # Check if email already exists
    existing_user = db.exec(
        select(User).where(User.email == request.email.lower())
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Generate unique user ID
    user_id = f"user_{uuid.uuid4().hex[:12]}"

    # Create new user with hashed password
    user = User(
        id=user_id,
        email=request.email.lower(),
        name=request.name,
        password_hash=hash_password(request.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return RegisterResponse(
        user_id=user.id,
        email=user.email,
        name=user.name,
    )


@router.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
    summary="User login",
    description="Authenticate user and receive JWT token",
)
async def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
) -> LoginResponse:
    """
    Authenticate user and return JWT token.

    - Verifies email exists
    - Verifies password matches hash
    - Returns JWT token with 7-day expiry

    Uses same error message for both invalid email and invalid password
    to prevent user enumeration attacks.
    """
    # Find user by email
    user = db.exec(
        select(User).where(User.email == request.email.lower())
    ).first()

    # Verify credentials (same error for security)
    if not user or not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token({"user_id": user.id})

    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
    )
