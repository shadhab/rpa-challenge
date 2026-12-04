
from unittest.mock import MagicMock

import pytest

from rpa_challenge.models.employee import Employee
from rpa_challenge.services.employee_processor import EmployeeProcessor


@pytest.fixture
def employee():
    return Employee(
        first_name="John",
        last_name="Smith",
        company_name="IT Solutions",
        role_in_company="Analyst",
        address="98 North Road",
        email="jsmith@itsolutions.co.uk",
        phone_number="40716543298",
    )


@pytest.fixture
def mock_challenge_page():
    return MagicMock()


@pytest.fixture
def processor(mock_challenge_page):
    return EmployeeProcessor(mock_challenge_page)


def configure_field_values(mock_challenge_page, employee):

    employee_data = {
        "First Name": employee.first_name,
        "Last Name": employee.last_name,
        "Company Name": employee.company_name,
        "Role in Company": employee.role_in_company,
        "Address": employee.address,
        "Email": employee.email,
        "Phone Number": employee.phone_number,
    }

    mock_fields = {}

    for label, value in employee_data.items():
        mock_field = MagicMock()
        mock_field.input_value.return_value = value
        mock_fields[label] = mock_field

    mock_challenge_page.get_field.side_effect = (
        lambda label: mock_fields[label]
    )

    return employee_data


def test_process_employee_success(
    processor,
    mock_challenge_page,
    employee
):
    employee_data = configure_field_values(
        mock_challenge_page,
        employee
    )

    processor.process_employee(employee, current_round=1)

    assert mock_challenge_page.fill_field.call_count == 7

    assert mock_challenge_page.fill_field.call_args_list == [
        ((label, value),)
        for label, value in employee_data.items()
    ]

    mock_challenge_page.submit_form.assert_called_once()

    mock_challenge_page.wait_for_next_round.assert_called_once_with(1)


def test_process_employee_does_not_submit_if_verification_fails(
    processor,
    mock_challenge_page,
    employee
):
    configure_field_values(
        mock_challenge_page,
        employee
    )

    incorrect_field = MagicMock()
    incorrect_field.input_value.return_value = "IncorrectName"

    original_side_effect = mock_challenge_page.get_field.side_effect

    def get_field_with_incorrect_name(label):
        if label == "First Name":
            return incorrect_field

        return original_side_effect(label)

    mock_challenge_page.get_field.side_effect = get_field_with_incorrect_name

    with pytest.raises(ValueError, match="Value mismatch"):
        processor.process_employee(employee, current_round=1)

    mock_challenge_page.submit_form.assert_not_called()

    mock_challenge_page.wait_for_next_round.assert_not_called()


def test_last_round_waits_for_completion(
    processor,
    mock_challenge_page,
    employee
):
    configure_field_values(
        mock_challenge_page,
        employee
    )

    mock_challenge_page.wait_for_completion.return_value = (
        "Congratulations! You completed the challenge."
    )

    processor.process_employee(employee, current_round=10)

    mock_challenge_page.submit_form.assert_called_once()

    mock_challenge_page.wait_for_completion.assert_called_once()

    mock_challenge_page.wait_for_next_round.assert_not_called()
