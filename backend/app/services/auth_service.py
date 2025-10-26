import re
from typing import Optional
from app.core.database import get_supabase_admin
from app.core.security import get_password_hash, verify_password, create_access_token, create_refresh_token
from app.models.user import UserCreate, UserLogin


class AuthService:
    @staticmethod
    def validate_password(password: str) -> tuple[bool, Optional[str]]:
        """Validate password strength"""
        if len(password) < 8 or len(password) > 64:
            return False, "密码长度必须在 8-64 字符之间"

        if not re.search(r'[0-9]', password):
            return False, "密码必须包含至少一个数字"

        if not re.search(r'[a-zA-Z]', password):
            return False, "密码必须包含至少一个字母"

        return True, None

    @staticmethod
    async def register_user(user_data: UserCreate) -> dict:
        """Register a new user"""
        db = get_supabase_admin()

        # Validate password
        is_valid, error_msg = AuthService.validate_password(user_data.password)
        if not is_valid:
            raise ValueError(error_msg)

        # Check if user exists
        existing = db.table("users").select("id").eq("email", user_data.email).execute()
        if existing.data:
            raise ValueError("该邮箱已被注册")

        # Hash password
        hashed_password = get_password_hash(user_data.password)

        # Insert user
        result = db.table("users").insert({
            "email": user_data.email,
            "password_hash": hashed_password
        }).execute()

        if not result.data:
            raise RuntimeError("用户创建失败")

        return result.data[0]

    @staticmethod
    async def login_user(user_data: UserLogin) -> dict:
        """Login user and return tokens"""
        db = get_supabase_admin()

        # Get user
        result = db.table("users").select("*").eq("email", user_data.email).execute()

        if not result.data:
            raise ValueError("邮箱或密码错误")

        user = result.data[0]

        # Verify password
        if not verify_password(user_data.password, user["password_hash"]):
            raise ValueError("邮箱或密码错误")

        # Create tokens
        token_data = {"sub": user["id"], "email": user["email"]}
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)

        # Store refresh token
        db.table("refresh_tokens").insert({
            "user_id": user["id"],
            "token": refresh_token
        }).execute()

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user": user
        }

    @staticmethod
    async def refresh_access_token(refresh_token: str) -> dict:
        """Refresh access token using refresh token"""
        from app.core.security import decode_token

        # Decode refresh token
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise ValueError("无效的 refresh token")

        db = get_supabase_admin()

        # Verify token exists in database
        result = db.table("refresh_tokens").select("*").eq("token", refresh_token).execute()
        if not result.data:
            raise ValueError("refresh token 不存在或已失效")

        # Create new access token
        token_data = {"sub": payload["sub"], "email": payload["email"]}
        access_token = create_access_token(token_data)

        return {"access_token": access_token}
