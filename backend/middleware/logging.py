"""
Request logging middleware for API observability.

Logs each request with:
- HTTP method
- Request path
- Response status code
- Duration in milliseconds

No PII (passwords, tokens) in logs per FR-015a clarification.
"""

import time
import logging
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

# Configure logger
logger = logging.getLogger("todo_api")
logger.setLevel(logging.INFO)

# Create console handler if not already configured
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log HTTP requests with timing information.

    Log format: METHOD /path STATUS duration_ms
    Example: POST /api/auth/login 200 45ms

    Sensitive paths (auth endpoints) are logged without request bodies
    to avoid exposing passwords in logs.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        """Process request and log details."""
        # Start timing
        start_time = time.time()

        # Process request
        response = await call_next(request)

        # Calculate duration
        duration_ms = int((time.time() - start_time) * 1000)

        # Log request details (no PII)
        logger.info(
            f"{request.method} {request.url.path} {response.status_code} {duration_ms}ms"
        )

        return response
