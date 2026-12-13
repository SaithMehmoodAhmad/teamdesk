from fastapi import Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    status_code = 400
    code = "app_error"

    def __init__(self, detail: str) -> None:
        self.detail = detail


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"


class BusinessRuleError(AppError):
    status_code = 409
    code = "business_rule_violation"


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    # "problem details" style (RFC 9457): consistent machine-readable errors
    return JSONResponse(
        status_code=exc.status_code,
        media_type="application/problem+json",
        content={
            "type": f"https://teamdesk.example.com/errors/{exc.code}",
            "title": exc.code.replace("_", " ").title(),
            "status": exc.status_code,
            "detail": exc.detail,
            "instance": str(request.url.path),
        },
    )
