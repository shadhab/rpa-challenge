from pathlib import Path

from playwright.sync_api import sync_playwright

from rpa_challenge.config.settings import get_settings
from rpa_challenge.exceptions import FileDownloadError
from rpa_challenge.utils.logger import get_logger

logger = get_logger(__name__)


def download_excel_file() -> Path:
    settings = get_settings()

    project_root = Path(__file__).resolve().parents[3]
    download_directory = project_root / "data" / "input"
    download_directory.mkdir(parents=True, exist_ok=True)

    destination = download_directory / "challenge.xlsx"

    try:
        with sync_playwright() as playwright:
            browser_type = getattr(playwright, settings.browser)

            browser = browser_type.launch(
                headless=settings.headless
            )

            try:
                page = browser.new_page()
                page.set_default_timeout(settings.default_timeout)

                logger.info("Opening RPA Challenge website")

                page.goto(
                    settings.base_url,
                    wait_until="domcontentloaded"
                )

                download_link = page.locator(
                    'a[href="./assets/downloadFiles/challenge.xlsx"]'
                )

                logger.info("Starting Excel file download")

                with page.expect_download() as download_info:
                    download_link.click()

                download = download_info.value
                download.save_as(destination)

                logger.info(
                    "Excel file downloaded successfully: %s",
                    destination
                )

                return destination

            finally:
                browser.close()

    except Exception as error:
        logger.exception("Excel file download failed")

        raise FileDownloadError(
            f"Could not download the challenge Excel file: {error}"
        ) from error