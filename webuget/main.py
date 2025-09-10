from contextlib import asynccontextmanager
from fastapi import FastAPI
import structlog
from webuget.version import __version__

from webuget.routers import health
from webuget.config.logging import setup_logging

setup_logging()
logger = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up...")

    yield
    logger.info("Shutting down...")


app = FastAPI(
    title="webuget",
    description="Webuget is a web application for managing your assets",
    lifespan=lifespan,
    version=__version__,
)


@app.get("/")
async def root():
    return {"message": "Hello from webuget!"}


app.include_router(health.router, prefix="/api", tags=["health"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
