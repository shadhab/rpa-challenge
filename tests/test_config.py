
from rpa_challenge.config.settings import get_settings


def test_settings_load_correctly():

    settings = get_settings()

    assert settings.app_name == "RPA Challenge Automation"
    assert settings.app_env == "development"
    assert settings.base_url == "https://rpachallenge.com/"

    assert settings.browser == "chromium"
    assert settings.headless is False

    assert settings.default_timeout == 15000
    assert settings.navigation_timeout == 30000

    assert settings.log_level == "INFO"

    assert settings.screenshot_on_failure is True
    assert settings.trace_on_failure is True
