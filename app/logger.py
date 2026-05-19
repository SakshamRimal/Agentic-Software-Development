import logging
import os
from pathlib import Path


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    # Prevent duplicate handlers (important in FastAPI reload mode)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # Safe base directory (works in local + Docker)
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Environment-controlled log dir
    log_dir = Path(os.getenv("LOG_DIR", BASE_DIR / "logs"))

    # Safety check: avoid absolute /app paths breaking local runs
    if log_dir.is_absolute() and str(log_dir).startswith("/app"):
        log_dir = BASE_DIR / "logs"

    # Create logs folder
    log_dir.mkdir(parents=True, exist_ok=True)

    log_file = log_dir / "app.log"

    # Formatter
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)

    # Console handler
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    # Attach handlers
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)

    logger.propagate = False

    return logger


# Global logger instance (optional convenience)
logger = get_logger("app")