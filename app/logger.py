import logging
import os
from datetime import datetime
from typing import Optional

_LOGGERS: dict[str, logging.Logger] = {}

LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name: Optional[str] = None) -> logging.Logger:
    logger_name = name or "classicmodels"
    if logger_name in _LOGGERS:
        return _LOGGERS[logger_name]

    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        log_file = os.path.join(
            LOG_DIR,
            f"app_{datetime.now().strftime('%Y-%m-%d')}.log",
        )
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    _LOGGERS[logger_name] = logger
    return logger


logger = get_logger("classicmodels")
