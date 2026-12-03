import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from rpa_challenge.config.settings import get_settings


def setup_logging():

    settings = get_settings()

    # Project root directory
    project_root = Path(__file__).resolve().parents[3]

    # Log file location
    log_path = project_root / settings.log_file

    # Create logs directory if it doesn't exist
    log_path.parent.mkdir(parents=True, exist_ok=True)

    # Log message format
    log_format = (
        "%(asctime)s | %(levelname)-8s | "
        "%(name)s | %(message)s"
    )

    formatter = logging.Formatter(
        fmt=log_format,
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # Rotating file handler
    file_handler = RotatingFileHandler(
        filename=log_path,
        maxBytes=5 * 1024 * 1024,
        backupCount=settings.log_backup_count,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Root logger configuration
    root_logger = logging.getLogger()

    root_logger.setLevel(settings.log_level)

    # Avoid duplicate handlers if initialized again
    if not root_logger.handlers:
        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)


def get_logger(name: str) -> logging.Logger:

    return logging.getLogger(name)
