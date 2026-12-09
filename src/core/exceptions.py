
class NexoraException(Exception):
    """Base exception for application-level errors."""

    def __init__(
        self,
        message: str,
        code: str = "INTERNAL_ERROR",
        status_code: int = 500,
    ):
        self.message = message
        self.code = code
        self.status_code = status_code

        super().__init__(message)


class ResourceNotFoundError(NexoraException):
    """Raised when a requested resource does not exist."""

    def __init__(
        self,
        message: str = "The requested resource was not found.",
    ):
        super().__init__(
            message=message,
            code="RESOURCE_NOT_FOUND",
            status_code=404,
        )


class ResourceConflictError(NexoraException):
    """Raised when a resource conflicts with existing data."""

    def __init__(
        self,
        message: str = "The requested operation conflicts with existing data.",
    ):
        super().__init__(
            message=message,
            code="RESOURCE_CONFLICT",
            status_code=409,
        )


class InvalidOperationError(NexoraException):
    """Raised when an operation cannot be performed."""

    def __init__(
        self,
        message: str = "The requested operation is invalid.",
    ):
        super().__init__(
            message=message,
            code="INVALID_OPERATION",
            status_code=400,
        )
