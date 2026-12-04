
from playwright.sync_api import sync_playwright

from rpa_challenge.config.settings import get_settings


URL = get_settings().base_url

EMPLOYEE = {
    "First Name": "John",
    "Last Name": "Smith",
    "Company Name": "IT Solutions",
    "Role in Company": "Analyst",
    "Address": "98 North Road",
    "Email": "jsmith@itsolutions.co.uk",
    "Phone Number": "40716543298",
}


def inspect_form(page, title):
    print(f"\n{'=' * 60}")
    print(title)
    print("=" * 60)

    print("\nVISIBLE BUTTONS:")

    for button in page.locator("button:visible").all():
        print(
            "Text:", repr(button.inner_text()),
            "| HTML:", button.evaluate("(el) => el.outerHTML")
        )

    print("\nFORM FIELDS:")

    for field in page.locator("rpa1-field:visible").all():
        print(
            "Label:", field.locator("label").inner_text(),
            "| Input name:",
            field.locator("input").get_attribute("name")
        )


def get_field(page, label):
    field = page.locator("rpa1-field").filter(
        has=page.locator(
            "label",
            has_text=label
        )
    ).locator("input")

    if field.count() != 1:
        raise RuntimeError(
            f"Expected one input for '{label}', found {field.count()}"
        )

    return field


def main():

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.set_default_timeout(15000)

        try:
            print("Opening RPA Challenge...")

            page.goto(
                URL,
                wait_until="domcontentloaded"
            )

            page.locator("rpa1-field").first.wait_for(
                state="visible"
            )

            inspect_form(page, "INITIAL PAGE")

            # Detect the actual visible button text.
            buttons = page.locator("button:visible")

            if buttons.count() != 1:
                raise RuntimeError(
                    f"Expected one visible button, found {buttons.count()}"
                )

            button = buttons.first
            button_text = button.inner_text().strip().upper()

            print("\nDETECTED BUTTON:", repr(button_text))

            if button_text == "START":

                print("\nStarting challenge...")

                button.click()

                # Wait until the button changes from START to ROUND.
                page.wait_for_function(
                    """() => {
                        const buttons = [...document.querySelectorAll("button")];

                        return buttons.some(button =>
                            button.innerText.trim().toUpperCase().startsWith("ROUND")
                        );
                    }"""
                )

                print("Challenge started successfully.")

            elif button_text.startswith("ROUND"):

                print("Challenge is already running.")

            else:
                raise RuntimeError(
                    f"Unexpected challenge button: {button_text}"
                )

            inspect_form(page, "FORM AFTER START")

            print("\nFILLING EMPLOYEE DATA...")

            for label, value in EMPLOYEE.items():

                field = get_field(page, label)
                field.fill(value)

                print(f"Filled: {label}")

            print("\nVERIFYING EMPLOYEE DATA...")

            for label, expected in EMPLOYEE.items():

                actual = get_field(page, label).input_value()

                assert actual == expected, (
                    f"Incorrect value for {label}: {actual}"
                )

                print(f"Verified: {label}")

            print("\nSUBMITTING EMPLOYEE...")

            page.locator('input[type="submit"]').click()

            page.wait_for_timeout(1000)

            inspect_form(page, "FORM AFTER SUBMISSION")

            print("\nPAGE TEXT:")
            print(page.locator("body").inner_text())

            input("\nPress Enter to close browser...")

        except Exception:
            print("\nINSPECTION FAILED.")

            page.screenshot(
                path="artifacts/failures/inspect_submission.png",
                full_page=True
            )

            raise

        finally:
            browser.close()


if __name__ == "__main__":
    main()
