"""
Database configuration and session management for Neon PostgreSQL.

Provides connection pooling and session management via SQLModel.
"""

import os
from typing import Generator
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session

# Load environment variables
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    raise ValueError(
        "DATABASE_URL environment variable is not set. "
        "Please set it to your Neon PostgreSQL connection string."
    )

# Ensure sslmode=require for Neon
if "sslmode" not in DATABASE_URL:
    DATABASE_URL = f"{DATABASE_URL}?sslmode=require"

# Create engine with connection pooling
# pool_size: Number of connections to keep open
# max_overflow: Additional connections allowed beyond pool_size
engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,  # Verify connections before use
    echo=False,  # Set to True for SQL debugging
)


def init_db() -> None:
    """
    Initialize database by creating all tables.

    Should be called on application startup to ensure
    all SQLModel tables exist in the database.
    """
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Create a database session for dependency injection.

    Yields:
        Session: SQLModel session that auto-closes after use.

    Usage:
        @app.get("/")
        def endpoint(session: Session = Depends(get_session)):
            ...
    """
    with Session(engine) as session:
        yield session
