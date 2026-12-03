
import logging

from rpa_challenge.core.orchestrator import run_automation
from rpa_challenge.utils.logger import setup_logging, get_logger


def main():

    # Initialize centralized logging
    setup_logging()

    logger = get_logger(__name__)

    try:

        logger.info("Starting RPA Challenge application")

        run_automation()

        logger.info("Application completed successfully")

    except Exception:

        logger.exception("Application terminated with an error")

        raise


if __name__ == "__main__":
    main()
