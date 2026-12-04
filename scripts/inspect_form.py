from playwright.sync_api import sync_playwright

URL = "https://rpachallenge.com/"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(URL, wait_until="domcontentloaded")

    labels = page.locator("label:visible")

    for label in labels.all():
        print("\n" + "=" * 60)

        print("LABEL TEXT:", label.inner_text())

        print("\nLABEL HTML:")
        print(label.evaluate("(element) => element.outerHTML"))

        print("\nPARENT HTML:")
        print(
            label.evaluate(
                "(element) => element.parentElement.outerHTML"
            )
        )

        print("\nGRANDPARENT HTML:")
        print(
            label.evaluate(
                "(element) => element.parentElement.parentElement.outerHTML"
            )
        )

    input("\nPress Enter to close...")
    browser.close()