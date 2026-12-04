import pandas as pd

from pathlib import Path

from rpa_challenge.exceptions import ExcelReadError
from rpa_challenge.models.employee import Employee


REQUIRED_COLUMNS = [
    "First Name",
    "Last Name",
    "Company Name",
    "Role in Company",
    "Address",
    "Email",
    "Phone Number",
]


def _convert_to_text(value):
    """Convert an Excel cell value to text, preserving missing values."""
    if pd.isna(value):
        return None

    return str(value).strip()


def read_employee_data(file_path: Path) -> list[Employee]:
    try:
        if not file_path.exists():
            raise ExcelReadError(
                f"Excel file not found: {file_path}"
            )

        # Read phone numbers as text instead of integers.
        dataframe = pd.read_excel(
            file_path,
            dtype={"Phone Number": "string"}
        )

        # Remove accidental whitespace from column headers.
        dataframe.columns = dataframe.columns.str.strip()

        if dataframe.empty:
            raise ExcelReadError(
                "Excel file contains no employee records."
            )

        # Verify that all required columns exist.
        missing_columns = [
            column
            for column in REQUIRED_COLUMNS
            if column not in dataframe.columns
        ]

        if missing_columns:
            raise ExcelReadError(
                f"Missing required Excel columns: {missing_columns}"
            )

        employees = []

        for index, row in dataframe.iterrows():
            try:
                employee = Employee(
                    first_name=_convert_to_text(row["First Name"]),
                    last_name=_convert_to_text(row["Last Name"]),
                    company_name=_convert_to_text(row["Company Name"]),
                    role_in_company=_convert_to_text(row["Role in Company"]),
                    address=_convert_to_text(row["Address"]),
                    email=_convert_to_text(row["Email"]),
                    phone_number=_convert_to_text(row["Phone Number"]),
                )

                employees.append(employee)

            except Exception as error:
                raise ExcelReadError(
                    f"Invalid employee data at Excel row {index + 2}: {error}"
                ) from error

        return employees

    except ExcelReadError:
        raise

    except Exception as error:
        raise ExcelReadError(
            f"Failed to read Excel file: {error}"
        ) from error