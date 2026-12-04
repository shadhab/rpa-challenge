from playwright.sync_api import (
    sync_playwright,
    Playwright,
    Browser,
    Page,
)

from rpa_challenge.config.settings import get_settings
from rpa_challenge.utils.logger import get_logger

logger = get_logger(__name__)


class BrowserManager:

    def __init__(self):
        self.settings = get_settings()

        self.playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.page: Page | None = None

    def start(self) -> Page:
        try:
            logger.info("Initializing Playwright")

            self.playwright = sync_playwright().start()

            browser_type = getattr(
                self.playwright,
                self.settings.browser
            )

            self.browser = browser_type.launch(
                headless=self.settings.headless
            )

            self.page = self.browser.new_page()

            self.page.set_default_timeout(
                self.settings.default_timeout
            )

            self.page.set_default_navigation_timeout(
                self.settings.navigation_timeout
            )

            logger.info("Browser launched successfully")

            return self.page

        except Exception:
            logger.exception("Browser initialization failed")
            self.close()
            raise

    def close(self):
        logger.info("Closing browser resources")

        if self.page:
            self.page.close()
            self.page = None

        if self.browser:
            self.browser.close()
            self.browser = None

        if self.playwright:
            self.playwright.stop()
            self.playwright = None

        logger.info("Browser resources closed")