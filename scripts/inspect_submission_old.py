from playwright.sync_api import sync_playwright

from rpa_challenge.config.settings import get_settings

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)

    # Create a fresh browser context.
    context = browser.new_context()
    page = context.new_page()

    page.goto(
        get_settings().base_url,
        wait_until="domcontentloaded"
    )

    page.wait_for_load_state("networkidle")

    print("\nPAGE TITLE:")
    print(page.title())

    print("\nCURRENT URL:")
    print(page.url)

    print("\nPAGE TEXT:")
    print(page.locator("body").inner_text())

    print("\nVISIBLE BUTTONS:")

    for button in page.locator("button:visible").all():
        print("-", button.inner_text())

    print("\nVISIBLE SUBMIT INPUTS:")
    print(
        page.locator('input[type="submit"]:visible').count()
    )

    print("\nVISIBLE FORM FIELDS:")

    for field in page.locator("rpa1-field:visible").all():
        print(
            "Label:",
            field.locator("label").inner_text(),
            "| Input count:",
            field.locator("input").count()
        )

    input("\nPress Enter to close...")
    browser.close()