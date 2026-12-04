from playwright.sync_api import Page, Locator

from rpa_challenge.utils.logger import get_logger

logger = get_logger(__name__)


class ChallengePage:

    def __init__(self, page: Page):
        self.page = page

 
    def open(self, url: str):
        logger.info("Opening RPA Challenge page")

        self.page.goto(
            url,
            wait_until="domcontentloaded"
        )

        self.page.locator("button:visible").first.wait_for(
            state="visible"
        )

        self.page.locator("rpa1-field").first.wait_for(
            state="visible"
        )

        logger.info("RPA Challenge page is ready")

    def get_field(self, label: str) -> Locator:
        field = self.page.locator(
            "rpa1-field"
        ).filter(
            has=self.page.locator(
                "label",
                has_text=label
            )
        ).locator("input")

        if field.count() != 1:
            raise ValueError(
                f"Expected exactly one input for '{label}', "
                f"found {field.count()}"
            )

        return field

    def fill_field(self, label: str, value: str):
        logger.debug("Filling field: %s", label)

        self.get_field(label).fill(value)

    def click_start(self):
        logger.info("Starting RPA Challenge")

        start_button = self.page.locator("button:visible").first

        start_button.wait_for(state="visible")

        button_text = start_button.inner_text().strip().upper()

        if button_text != "START":
            raise ValueError(
                f"Expected START button, found: {button_text}"
            )

        start_button.click()

        # Wait until the challenge starts and the button changes to ROUND 1.
        self.page.wait_for_function(
            """() => {
                const button = document.querySelector("button");
                return button &&
                    button.innerText.trim().toUpperCase() === "ROUND 1";
            }"""
        )

        logger.info("RPA Challenge started successfully")



    def submit_form(self):
        logger.info("Submitting employee form")

        self.page.locator(
            'input[type="submit"]'
        ).click()


    def wait_for_next_round(self, current_round: int):

        next_round = current_round + 1

        expected_round = f"ROUND {next_round}"

        self.page.wait_for_function(
            """(expectedRound) => {
                const button = document.querySelector("button");

                return button &&
                    button.innerText.trim().toUpperCase() === expectedRound;
            }""",
            arg=expected_round
        )

        logger.info("Advanced to round %s", next_round)

    def wait_for_completion(self) -> str:
        logger.info("Waiting for challenge completion")

        # Wait until the completion message appears.
        self.page.wait_for_function(
            """() => {
                const pageText = document.body.innerText.toLowerCase();
                return pageText.includes("congrat");
            }"""
        )

        # Capture the final result displayed on the page.
        result_text = self.page.locator("body").inner_text()

        logger.info("Challenge completion confirmed")

        return result_text


