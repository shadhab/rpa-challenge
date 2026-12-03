import logging

from rpa_challenge.utils.logger import (
    setup_logging,
    get_logger
)


def test_logger_initialization():

    setup_logging()

    logger = get_logger("test_module")

    assert isinstance(logger, logging.Logger)

    logger.info("Logging system test successful")