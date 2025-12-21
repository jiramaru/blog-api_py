from fastapi import Request
from fastapi.responses import JSONResponse
from utils.response import ErrorResponse
from utils.exceptions import APIException
from datetime import datetime


async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    if isinstance(exc, APIException):
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                message=exc.detail, timestamp=datetime.utcnow()
            ).dict(),
        )

    # Unexpected error
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            message="Internal Server Error", timestamp=datetime.utcnow()
        ).dict(),
    )
