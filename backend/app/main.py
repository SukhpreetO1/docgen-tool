import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from prometheus_client import start_http_server
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler
from app.middleware.rate_limiter import limiter

from app.config.settings import LOG_DIR
from app.services.log_service import setup_logger
from app.services.metrics_service import PROJECTS_TOTAL, WATCH_PATHS_TOTAL
from app.db.repositories import get_watch_paths, projects_col
from app.core.scanner import scan_projects
from app.core.watcher import start_watcher
from app.api.routes import register_routes


# ------------------------------------------------------------------------------
# Logging setup (safe at import time)
# ------------------------------------------------------------------------------
os.makedirs(LOG_DIR, exist_ok=True)
setup_logger(f"{LOG_DIR}/docgen.log")


# ------------------------------------------------------------------------------
# Lifespan (Startup / Shutdown)
# ------------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handles application startup and shutdown events.
    """

    # --- Prometheus metrics server ---
    start_http_server(8001)

    # --- Load watch paths ---
    watch_paths = get_watch_paths()

    WATCH_PATHS_TOTAL.set(len(watch_paths))
    PROJECTS_TOTAL.set(projects_col.count_documents({}))

    # --- Initial scan ---
    for wp in watch_paths:
        scan_projects(wp["path"])

    # --- Start filesystem watcher ---
    start_watcher([wp["path"] for wp in watch_paths])

    yield

    # --- Graceful shutdown hooks (future-ready) ---
    # stop_watcher()
    # close_db_connections()


# ------------------------------------------------------------------------------
# FastAPI App
# ------------------------------------------------------------------------------
app = FastAPI(
    title="DocGen Tool API",
    description="Backend API for DocGen Tool",
    version="1.0.0",
    lifespan=lifespan,
)

register_routes(app)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)