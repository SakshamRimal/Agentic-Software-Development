from fastapi import FastAPI

from app.logger import get_logger
from app.routers.counts_router import router as counts_router

logger = get_logger(__name__)

app = FastAPI(title="Factor VIII Concurrency API")
app.include_router(counts_router)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("Application startup")
