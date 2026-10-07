class ProjectError(Exception):
    """Base exception for expected project errors."""

class InputValidationError(ProjectError):
    """Raised when an inventory does not match the expected schema."""

class StorageError(ProjectError):
    """Raised when local persistence fails."""
