from typing import Any, Dict, Optional
from datetime import datetime
from pydantic import BaseModel


class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    timestamp: datetime = None

    def __init__(self, **data: Any):
        if "timestamp" not in data or data["timestamp"] is None:
            data["timestamp"] = datetime.utcnow()
        super().__init__(**data)


class SuccessResponse(ApiResponse):
    def __init__(self, message: str = "Success", data: Optional[Any] = None, **kwargs):
        super().__init__(success=True, message=message, data=data, **kwargs)


class ErrorResponse(ApiResponse):
    def __init__(self, message: str = "Error", data: Optional[Any] = None, **kwargs):
        super().__init__(status="error", message=message, data=data, **kwargs)
