from playwright.sync_api import sync_playwright

URL = "https://rpachallenge.com/"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(URL, wait_until="domcontentloaded")
    page.wait_for_load_state("networkidle")

    print("\nPAGE TITLE:")
    print(page.title())

    print("\nVISIBLE BUTTONS:")
    for button in page.locator("button:visible").all():
        print("-", button.inner_text())

    print("\nVISIBLE LINKS:")
    for link in page.locator("a:visible").all():
        print(
            "- Text:", link.inner_text(),
            "| URL:", link.get_attribute("href")
        )

    print("\nVISIBLE INPUTS:")
    for field in page.locator("input:visible").all():
        print(
            "- Type:", field.get_attribute("type"),
            "| Name:", field.get_attribute("name"),
            "| Placeholder:", field.get_attribute("placeholder")
        )

    input("\nPress Enter to close the browser...")
    browser.close()