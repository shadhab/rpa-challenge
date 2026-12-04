import pandas as pd
import pytest

from pathlib import Path

from rpa_challenge.readers.excel_reader import read_employee_data
from rpa_challenge.exceptions import ExcelReadError


@pytest.fixture
def sample_excel_file(tmp_path):
    file_path = tmp_path / "employees.xlsx"

    dataframe = pd.DataFrame([
        {
            "First Name": "John",
            "Last Name": "Doe",
            "Company Name": "ABC Technologies",
            "Role in Company": "Developer",
            "Address": "New York",
            "Email": "john@example.com",
            "Phone Number": "1234567890"
        }
    ])

    dataframe.to_excel(file_path, index=False)

    return file_path


def test_read_employee_data_successfully(sample_excel_file):
    employees = read_employee_data(sample_excel_file)

    assert len(employees) == 1
    assert employees[0].first_name == "John"
    assert employees[0].last_name == "Doe"
    assert employees[0].company_name == "ABC Technologies"


def test_missing_excel_file():
    file_path = Path("nonexistent.xlsx")

    with pytest.raises(ExcelReadError):
        read_employee_data(file_path)


def test_empty_excel_file(tmp_path):
    file_path = tmp_path / "empty.xlsx"

    dataframe = pd.DataFrame(columns=[
        "First Name",
        "Last Name",
        "Company Name",
        "Role in Company",
        "Address",
        "Email",
        "Phone Number"
    ])

    dataframe.to_excel(file_path, index=False)

    with pytest.raises(ExcelReadError):
        read_employee_data(file_path)


def test_invalid_employee_data(tmp_path):
    file_path = tmp_path / "invalid.xlsx"

    dataframe = pd.DataFrame([
        {
            "First Name": "",
            "Last Name": "Doe",
            "Company Name": "ABC Technologies",
            "Role in Company": "Developer",
            "Address": "New York",
            "Email": "john@example.com",
            "Phone Number": "1234567890"
        }
    ])

    dataframe.to_excel(file_path, index=False)

    with pytest.raises(ExcelReadError):
        read_employee_data(file_path)



def test_reader_normalizes_excel_column_headers(tmp_path):
    file_path = tmp_path / "whitespace_headers.xlsx"

    dataframe = pd.DataFrame([
        {
            "First Name": "John",
            "Last Name ": "Doe",  # Intentional trailing space
            "Company Name": "ABC Technologies",
            "Role in Company": "Developer",
            "Address": "New York",
            "Email": "john@example.com",
            "Phone Number": "0123456789"
        }
    ])

    dataframe.to_excel(file_path, index=False)

    employees = read_employee_data(file_path)

    assert employees[0].last_name == "Doe"


def test_reader_preserves_phone_number_as_string(tmp_path):
    file_path = tmp_path / "phone_number.xlsx"

    dataframe = pd.DataFrame([
        {
            "First Name": "John",
            "Last Name": "Doe",
            "Company Name": "ABC Technologies",
            "Role in Company": "Developer",
            "Address": "New York",
            "Email": "john@example.com",
            "Phone Number": "0123456789"
        }
    ])

    dataframe.to_excel(file_path, index=False)

    employees = read_employee_data(file_path)

    assert employees[0].phone_number == "0123456789"
    assert isinstance(employees[0].phone_number, str)