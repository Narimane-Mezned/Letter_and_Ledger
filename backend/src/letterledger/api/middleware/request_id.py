# for every request, the middleware gives the request an ID, measures how long it takes,
# writes one log line and sends the ID back to the caller

import re
import time  # to measure the duration of the request
import uuid  # to generate unique IDs for requests
from collections.abc import Awaitable, Callable

import structlog  # the logging library (for the per-request memory)
from fastapi import Request, Response  # what comes in, what comes out
from starlette.middleware.base import BaseHTTPMiddleware  # parent class of every simple middleware

from letterledger.infrastructure.observability.logging import get_logger

# the header name that carries the request ID (a common convention)
REQUEST_ID_HEADER = "X-Request-ID"
_VALID_REQUEST_ID = re.compile(r"^[A-Za-z0-9-]{8,64}$")

logger = get_logger("letterledger.http")  # the file's logger


# our middleware inherits from BaseHTTPMiddleware:
class RequestIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self,
        request: Request,
        # call_next: a function meaning "pass the request to the next step"
        # (the next middleware, or the endpoint).
        # This is the Chain of Responsibility: each link does its part, then hands over.
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        incoming = request.headers.get(REQUEST_ID_HEADER, "")
        request_id = incoming if _VALID_REQUEST_ID.match(incoming) else str(uuid.uuid4())

        structlog.contextvars.clear_contextvars()  # forget the previous request's values
        structlog.contextvars.bind_contextvars(request_id=request_id)  # remember this request's ID
        # contextvars = a per-request memory: once the ID is stored there,
        # it is automatically passed to every log line in this request

        start = time.perf_counter()  # start the timer
        try:
            response = await call_next(request)  # the endpoint runs here
        except Exception:
            logger.exception("request_failed", method=request.method, path=request.url.path)
            raise
        duration_ms = round((time.perf_counter() - start) * 1000, 1)  # stop the timer

        # one log per request
        logger.info(
            "request_completed",
            method=request.method,
            path=request.url.path,
            status_code=response.status_code,
            duration_ms=duration_ms,
        )
        response.headers[REQUEST_ID_HEADER] = request_id
        return response
