from rpa_challenge.browser.browser_manager import BrowserManager


def test_browser_manager_starts_and_closes():
    manager = BrowserManager()

    page = manager.start()

    assert page is not None
    assert manager.browser is not None
    assert manager.playwright is not None

    manager.close()

    assert manager.page is None
    assert manager.browser is None
    assert manager.playwright is None