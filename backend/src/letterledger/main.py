# main.py is the entry point of the backend:
# the file that builds the app, connects every other part,
# and manages what happens when the app starts and stops.

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI  # the class that represents our web app

from letterledger.api.middleware.request_id import RequestIdMiddleware
from letterledger.api.v1 import health
from letterledger.config import get_settings
from letterledger.infrastructure.db.engine import create_engine
from letterledger.infrastructure.observability.logging import configure_logging, get_logger

# creates a logger named letterledger.app
# every log line from this file carries that name, so you know where it came from
logger = get_logger("letterledger.app")


# the startup and the shutdown
# everything before yield runs once when the app starts
# everything after yield runs once when the app stops
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()  # read the settings from the environment variables and .env file
    # function heki jeya mel engine.py: creates the connection pool
    # (= the group of database connections that the app keeps and reuses)
    app.state.engine = create_engine(settings.database_url.get_secret_value())
    logger.info("app_started", environment=settings.environment)  # log "started"
    yield  # the app runs here
    await app.state.engine.dispose()  # close all connections
    logger.info("app_stopped")  # log "stopped"


# the factory function that creates the FastAPI app and connects all the parts together:
def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(
        level=settings.log_level,
        json_output=settings.environment != "development",
    )
    app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)  # creates the app
    # every request now passes through RequestIdMiddleware (ID + timer + log line)
    app.add_middleware(RequestIdMiddleware)
    app.include_router(health.router)  # plug in /health/live and /health/ready
    return app


app = create_app()
