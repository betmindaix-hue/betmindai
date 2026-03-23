from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

from app.core.logger import logger


async def global_exception_handler(request: Request, exc: Exception):
    """
    Uygulama geneli için son savunma katmanı.

    HEDEF:
    - Beklenmeyen hatalarda her zaman tutarlı JSON dönmek
    - Frontend'in okuyabildiği `detail` alanını garanti etmek
    - Internal exception bilgisini loglamak ama kullanıcıya sızdırmamak
    """

    # HTTPException ise mümkün olduğunca kendi detail/status bilgisini koru
    if isinstance(exc, HTTPException):
        detail = exc.detail if exc.detail else "Request failed"

        logger.warning(
            "HTTP error | path=%s | status=%s | detail=%s",
            request.url.path,
            exc.status_code,
            detail,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": "http_error",
                "detail": detail,
            },
        )

    # Beklenmeyen tüm hatalar
    logger.exception(
        "Unhandled error | path=%s | method=%s | error=%s",
        request.url.path,
        request.method,
        str(exc),
    )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "internal_server_error",
            "detail": "Internal server error",
        },
    )