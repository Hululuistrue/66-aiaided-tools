from pydantic import BaseModel
from typing import Optional, Any


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: Optional[dict] = None


class APIResponse(BaseModel):
    data: Optional[Any] = None
    error: Optional[ErrorDetail] = None

    @classmethod
    def success(cls, data: Any):
        return cls(data=data, error=None)

    @classmethod
    def error(cls, code: str, message: str, details: Optional[dict] = None):
        return cls(data=None, error=ErrorDetail(code=code, message=message, details=details))
