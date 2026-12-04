from playwright.sync_api import sync_playwright

from rpa_challenge.browser.browser_manager import BrowserManager
from rpa_challenge.config.settings import get_settings
from rpa_challenge.pages.challenge_page import ChallengePage


def test_all_form_fields_can_be_identified():
    manager = BrowserManager()

    try:
        page = manager.start()

        challenge = ChallengePage(page)

        challenge.open(get_settings().base_url)

        expected_fields = [
            "First Name",
            "Last Name",
            "Company Name",
            "Role in Company",
            "Address",
            "Email",
            "Phone Number",
        ]

        for field_name in expected_fields:
            locator = challenge.get_field(field_name)

            assert locator.count() == 1
            assert locator.is_visible()

    finally:
        manager.close()