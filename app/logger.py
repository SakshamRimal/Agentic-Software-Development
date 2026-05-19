import logging
import os


def _build_logger() -> logging.Logger:
	logger_instance = logging.getLogger("app")
	if logger_instance.handlers:
		return logger_instance

	log_level = os.getenv("LOG_LEVEL", "INFO").upper()
	level = getattr(logging, log_level, logging.INFO)
	logger_instance.setLevel(level)

	formatter = logging.Formatter(
		"%(asctime)s %(levelname)s %(name)s %(message)s",
		datefmt="%Y-%m-%d %H:%M:%S",
	)
	stream_handler = logging.StreamHandler()
	stream_handler.setFormatter(formatter)

	log_dir = os.getenv("LOG_DIR", "/app/logs")
	os.makedirs(log_dir, exist_ok=True)
	file_handler = logging.FileHandler(os.path.join(log_dir, "app.log"))
	file_handler.setFormatter(formatter)

	logger_instance.addHandler(stream_handler)
	logger_instance.addHandler(file_handler)
	logger_instance.propagate = False

	return logger_instance


logger = _build_logger()
