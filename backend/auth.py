"""
Authentication utilities for JWT token management and password hashing.

Provides functions for:
- Password hashing and verification (bcrypt)
- JWT token generation and verification (python-jose)
"""

import os
from datetime import datetime, timedelta
from typing import Optional
from dotenv import load_dotenv
from jose import JWTError, jwt
from passlib.context import CryptContext

# Load environment variables
load_dotenv()

# JWT Configuration
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
if SECRET_KEY is None or len(SECRET_KEY) < 32:
    raise ValueError(
        "BETTER_AUTH_SECRET must be set and at least 32 characters. "
        "Generate a secure key for production use."
    )

ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_DAYS = int(os.getenv("JWT_EXPIRATION_DAYS", "7"))

# Password hashing configuration
# Using bcrypt with cost factor 12 (default for CryptContext)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password to hash.

    Returns:
        Bcrypt hash string.

    Example:
        >>> hashed = hash_password("mypassword")
        >>> hashed.startswith("$2b$")
        True
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash.

    Args:
        plain_password: Plain text password to verify.
        hashed_password: Bcrypt hash to compare against.

    Returns:
        True if password matches hash, False otherwise.

    Example:
        >>> hashed = hash_password("mypassword")
        >>> verify_password("mypassword", hashed)
        True
        >>> verify_password("wrongpassword", hashed)
        False
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token.

    Args:
        data: Dictionary of claims to include in the token.
              Should include 'user_id' for authentication.
        expires_delta: Optional custom expiration time.
                      Defaults to JWT_EXPIRATION_DAYS (7 days).

    Returns:
        Encoded JWT token string.

    Example:
        >>> token = create_access_token({"user_id": "user_123"})
        >>> isinstance(token, str)
        True
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """
    Verify and decode a JWT token.

    Args:
        token: JWT token string to verify.

    Returns:
        Decoded token payload if valid, None if invalid or expired.

    Example:
        >>> token = create_access_token({"user_id": "user_123"})
        >>> payload = verify_token(token)
        >>> payload["user_id"]
        'user_123'
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def get_user_id_from_token(token: str) -> Optional[str]:
    """
    Extract user_id from a JWT token.

    Args:
        token: JWT token string.

    Returns:
        User ID string if valid token, None otherwise.

    Example:
        >>> token = create_access_token({"user_id": "user_123"})
        >>> get_user_id_from_token(token)
        'user_123'
    """
    payload = verify_token(token)
    if payload is None:
        return None

    return payload.get("user_id")
