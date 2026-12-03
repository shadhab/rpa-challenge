
import pytest

from rpa_challenge.exceptions import (
    AutomationError,
    BusinessException,
    SystemException,
    DataValidationError,
    ExcelReadError
)


def test_business_exception_hierarchy():

    error = DataValidationError("Missing Employee ID")

    assert isinstance(error, DataValidationError)
    assert isinstance(error, BusinessException)
    assert isinstance(error, AutomationError)


def test_system_exception_hierarchy():

    error = ExcelReadError("Excel file corrupted")

    assert isinstance(error, ExcelReadError)
    assert isinstance(error, SystemException)
    assert isinstance(error, AutomationError)


def test_custom_exception_can_be_raised():

    with pytest.raises(DataValidationError):

        raise DataValidationError("Invalid employee data")
