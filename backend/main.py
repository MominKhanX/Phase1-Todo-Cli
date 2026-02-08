"""
Todo Web Application - FastAPI Backend
Multi-user task management with JWT authentication
"""

import os
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import init_db
from routes.auth import router as auth_router
from routes.tasks import router as tasks_router
from middleware.logging import RequestLoggingMiddleware

# Load environment variables
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler.

    Initializes database tables on startup.
    """
    # Startup: Initialize database
    init_db()
    yield
    # Shutdown: cleanup if needed


app = FastAPI(
    title="Todo Web Application API",
    description="Multi-user todo application with JWT authentication",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS configuration
# Allow frontend URL from environment variable
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")

# Also allow common development origins
allowed_origins = [
    frontend_url,
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Remove duplicates
allowed_origins = list(set(allowed_origins))

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add request logging middleware
app.add_middleware(RequestLoggingMiddleware)

# Register routers
app.include_router(auth_router)
app.include_router(tasks_router)


@app.get("/")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok"}


@app.get("/api/health")
async def api_health():
    """API health check endpoint"""
    return {"status": "ok", "service": "todo-api"}
