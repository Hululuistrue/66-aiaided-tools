from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from app.core.security import decode_token

security = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security)
) -> Optional[dict]:
    """Get current user from JWT token (optional for guest access)"""
    if not credentials:
        return None

    token = credentials.credentials
    payload = decode_token(token)

    if not payload or payload.get("type") != "access":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "UNAUTHORIZED", "message": "Token 无效或已过期"}
        )

    return {
        "id": payload.get("sub"),
        "email": payload.get("email"),
        "is_guest": False
    }


async def get_current_user_or_guest(
    user: Optional[dict] = Depends(get_current_user)
) -> dict:
    """Get current user or mark as guest"""
    if user:
        return user
    return {"is_guest": True}


async def require_authenticated_user(
    user: Optional[dict] = Depends(get_current_user)
) -> dict:
    """Require authenticated user (no guest allowed)"""
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "UNAUTHORIZED", "message": "请先登录"}
        )
    return user
