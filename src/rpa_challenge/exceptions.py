
class AutomationError(Exception):
    """Base exception for the automation application."""


# Business exceptions

class BusinessException(AutomationError):
    """Raised when business data or business rules are invalid."""


class DataValidationError(BusinessException):
    """Raised when input data fails validation."""


# System exceptions

class SystemException(AutomationError):
    """Raised when a technical operation fails."""


class ConfigurationError(SystemException):
    """Raised when application configuration is invalid."""


class ExcelReadError(SystemException):
    """Raised when an Excel file cannot be read."""


class BrowserLaunchError(SystemException):
    """Raised when browser initialization fails."""


class ElementInteractionError(SystemException):
    """Raised when browser element interaction fails."""


class FormSubmissionError(SystemException):
    """Raised when form submission fails."""


class ReportGenerationError(SystemException):
    """Raised when report generation fails."""

class FileDownloadError(SystemException):
    """Raised when a file download fails."""