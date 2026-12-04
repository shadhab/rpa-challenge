
from rpa_challenge.config.settings import get_settings
from rpa_challenge.utils.logger import get_logger

from rpa_challenge.services.excel_downloader import download_excel_file
from rpa_challenge.readers.excel_reader import read_employee_data
from rpa_challenge.browser.browser_manager import BrowserManager
from rpa_challenge.pages.challenge_page import ChallengePage
from rpa_challenge.services.employee_processor import EmployeeProcessor

logger = get_logger(__name__)


def run_automation():

    settings = get_settings()

    logger.info("=" * 60)
    logger.info("Automation execution started")
    logger.info("Application: %s", settings.app_name)
    logger.info("Environment: %s", settings.app_env)
    logger.info("Website: %s", settings.base_url)
    logger.info("Browser: %s", settings.browser)
    logger.info("=" * 60)

    browser_manager = None

    try:

        # STEP 1: Download Excel.
        logger.info("STEP 1: Downloading employee Excel file")

        excel_file = download_excel_file()

        # STEP 2: Read and validate employee records.
        logger.info("STEP 2: Reading employee records")

        employees = read_employee_data(excel_file)

        logger.info(
            "Successfully loaded %s employee records",
            len(employees)
        )

        if len(employees) != 10:
            raise ValueError(
                f"Expected 10 employee records, found {len(employees)}"
            )

        # STEP 3: Initialize browser.
        logger.info("STEP 3: Initializing browser")

        browser_manager = BrowserManager()
        page = browser_manager.start()

        # STEP 4: Open challenge website.
        logger.info("STEP 4: Opening RPA Challenge")

        challenge_page = ChallengePage(page)
        challenge_page.open(settings.base_url)

        # STEP 5: Start challenge.
        logger.info("STEP 5: Starting challenge")

        challenge_page.click_start()

        # STEP 6: Initialize employee processor.
        logger.info("STEP 6: Initializing employee processor")

        employee_processor = EmployeeProcessor(challenge_page)

        # STEP 7: Process all 10 employees.
        logger.info("STEP 7: Processing employee records")

        for current_round, employee in enumerate(employees, start=1):

            logger.info(
                "Starting round %s of 10",
                current_round
            )

            employee_processor.process_employee(
                employee=employee,
                current_round=current_round
            )

        logger.info(
            "All 10 employee records processed successfully"
        )

        logger.info(
            "RPA Challenge automation completed successfully"
        )

    except Exception:

        logger.exception("Automation execution failed")

        raise

    finally:

        if browser_manager:
            browser_manager.close()

        logger.info("Automation execution finished")
        logger.info("=" * 60)
