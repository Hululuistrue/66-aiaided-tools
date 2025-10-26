from fastapi import APIRouter, HTTPException, status
from app.models.user import UserCreate, UserLogin, TokenResponse, RefreshTokenRequest
from app.models.response import APIResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=APIResponse)
async def register(user_data: UserCreate):
    """Register a new user"""
    try:
        user = await AuthService.register_user(user_data)
        return APIResponse.success({"userId": user["id"]})
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"code": "INVALID_ARGUMENT", "message": str(e)}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"code": "INTERNAL_ERROR", "message": "注册失败，请稍后重试"}
        )


@router.post("/login", response_model=APIResponse)
async def login(user_data: UserLogin):
    """Login user and return tokens"""
    try:
        result = await AuthService.login_user(user_data)
        return APIResponse.success({
            "accessToken": result["access_token"],
            "refreshToken": result["refresh_token"]
        })
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "UNAUTHORIZED", "message": str(e)}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"code": "INTERNAL_ERROR", "message": "登录失败，请稍后重试"}
        )


@router.post("/refresh", response_model=APIResponse)
async def refresh_token(request: RefreshTokenRequest):
    """Refresh access token"""
    try:
        result = await AuthService.refresh_access_token(request.refresh_token)
        return APIResponse.success({"accessToken": result["access_token"]})
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "UNAUTHORIZED", "message": str(e)}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"code": "INTERNAL_ERROR", "message": "Token 刷新失败"}
        )
