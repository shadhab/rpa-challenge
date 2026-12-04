from playwright.sync_api import sync_playwright

URL = "https://rpachallenge.com/"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(URL, wait_until="domcontentloaded")

    print("\nVISIBLE LABELS:")

    labels = page.locator("label:visible")

    for label in labels.all():
        print(
            "Text:", repr(label.inner_text()),
            "| For:", label.get_attribute("for")
        )

    print("\nVISIBLE INPUTS:")

    inputs = page.locator("input:visible")

    for field in inputs.all():
        print(
            "Name:", field.get_attribute("name"),
            "| Type:", field.get_attribute("type"),
            "| Placeholder:", field.get_attribute("placeholder"),
            "| Associated label:", field.get_attribute("aria-label")
        )

    print("\nLABEL LOCATOR CHECK:")

    field_names = [
        "First Name",
        "Last Name",
        "Company Name",
        "Role in Company",
        "Address",
        "Email",
        "Phone Number",
    ]

    for name in field_names:
        print(
            f"{name}:",
            page.get_by_label(name, exact=True).count()
        )

    input("\nPress Enter to close...")
    browser.close()