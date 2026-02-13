from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.core.config import settings


def create_application() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        debug=settings.DEBUG,
        version="0.1.0",
    )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        _ = request
        detail = exc.detail
        if isinstance(detail, dict):
            error_message = str(detail.get("error") or detail.get("message") or "Request failed")
            errors: Any = detail.get("errors")
        else:
            error_message = str(detail)
            errors = None

        payload: dict[str, Any] = {
            "success": False,
            "error": error_message,
        }
        if errors is not None:
            payload["errors"] = errors

        return JSONResponse(status_code=exc.status_code, content=payload, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def request_validation_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        _ = request
        return JSONResponse(
            status_code=422,
            content={
                "success": False,
                "error": "Validation error",
                "errors": exc.errors(),
            },
        )

    app.include_router(api_router)
    return app


app = create_application()
