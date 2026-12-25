from typing import Any


class AppError(Exception):
    """Base class for all domain errors.

    Each subclass declares its own HTTP status and machine-readable code,
    so one generic handler can translate any of them into a response.
    Services raise these. They never import FastAPI or raise HTTPException.
    """

    status_code: int = 500
    code: str = "internal_error"
    default_message: str = "Internal server error"

    def __init__(self, message: str | None = None, *, details: Any = None):
        self.message = message or self.default_message
        self.details = details
        super().__init__(self.message)


class BadRequestError(AppError):
    status_code = 400
    code = "bad_request"
    default_message = "Bad request"


class UnauthorizedError(AppError):
    status_code = 401
    code = "unauthorized"
    default_message = "Authentication required"


class ForbiddenError(AppError):
    status_code = 403
    code = "forbidden"
    default_message = "You do not have permission to do this"


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"

    def __init__(self, entity: str, entity_id: int | str | None = None):
        message = f"{entity} {entity_id} not found" if entity_id is not None else f"{entity} not found"
        super().__init__(message, details={"entity": entity, "id": entity_id})


class ConflictError(AppError):
    status_code = 409
    code = "conflict"
    default_message = "Resource already exists"


class BusinessRuleError(AppError):
    """Request is well-formed but violates a business rule."""

    status_code = 422
    code = "business_rule_violation"
    default_message = "Business rule violated"