from fastapi import APIRouter, Request, Response, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

# SQLAlchemyError: the family of database errors.

# the router:
router = APIRouter(prefix="/health", tags=["health"])  # every path in this file starts with /health


# live = "is the app running at all?"
@router.get("/live")
async def live() -> dict[str, str]:
    return {"status": "ok"}


# ready = "is the app ready to serve requests?"
# = can the app reach the database? can it run queries?
@router.get("/ready")
async def ready(request: Request, response: Response) -> dict[str, str]:
    try:
        # borrow a connection from the pool stored in main.py's lifespan;
        # it is given back automatically at the end of the block => that's a context manager
        async with request.app.state.engine.connect() as connection:
            await connection.execute(text("SELECT 1"))  # SELECT 1: the simplest query
    except (SQLAlchemyError, OSError, TimeoutError):
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        # code 503 = service unavailable = the app is not ready to serve requests
        # because it cannot reach the database
        return {"status": "unavailable"}
    return {"status": "ok"}  # code 200 = OK = the app is ready
