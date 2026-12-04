
from rpa_challenge.models.employee import Employee
from rpa_challenge.pages.challenge_page import ChallengePage
from rpa_challenge.utils.logger import get_logger

logger = get_logger(__name__)


class EmployeeProcessor:

    def __init__(self, challenge_page: ChallengePage):
        self.challenge_page = challenge_page

    def process_employee(
        self,
        employee: Employee,
        current_round: int
    ):

        logger.info(
            "Processing employee: %s %s | Round: %s",
            employee.first_name,
            employee.last_name,
            current_round
        )

        employee_data = {
            "First Name": employee.first_name,
            "Last Name": employee.last_name,
            "Company Name": employee.company_name,
            "Role in Company": employee.role_in_company,
            "Address": employee.address,
            "Email": employee.email,
            "Phone Number": employee.phone_number,
        }

        # Step 1: Fill all seven fields.
        for label, value in employee_data.items():
            self.challenge_page.fill_field(label, value)

        # Step 2: Verify all entered values.
        for label, expected_value in employee_data.items():

            actual_value = self.challenge_page.get_field(
                label
            ).input_value()

            if actual_value != expected_value:
                raise ValueError(
                    f"Value mismatch for {label}. "
                    f"Expected: {expected_value}, "
                    f"Actual: {actual_value}"
                )

        logger.info("Employee data verified successfully")

        # Step 3: Submit the form.
        self.challenge_page.submit_form()

        # Step 4: Verify the submission result.
        if current_round < 10:

            self.challenge_page.wait_for_next_round(
                current_round
            )

        elif current_round == 10:

            completion_result = (
                self.challenge_page.wait_for_completion()
            )

            logger.info(
                "Final challenge result:\n%s",
                completion_result
            )

        else:
            raise ValueError(
                f"Invalid challenge round: {current_round}"
            )

        logger.info(
            "Employee successfully processed: %s %s | Round: %s",
            employee.first_name,
            employee.last_name,
            current_round
        )
