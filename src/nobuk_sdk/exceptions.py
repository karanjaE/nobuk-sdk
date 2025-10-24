"""Custom exceptions for Nobuk SDK"""


class NobukError(Exception):
    """Base exception for all Nobuk SDK errors"""
    pass


class NobukAuthError(NobukError):
    """Raised when authentication fails"""
    pass


class NobukAPIError(NobukError):
    """Raised when API request fails"""

    def __init__(self, message: str, status_code: int = None, response_data: dict = None):
        super().__init__(message)
        self.status_code = status_code
        self.response_data = response_data
