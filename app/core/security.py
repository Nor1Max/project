from app.core.config import settings
from authx import AuthX, AuthXConfig
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


config = AuthXConfig(
    JWT_SECRET_KEY=settings.jwt_secret_key,
    JWT_ACCESS_COOKIE_NAME=settings.jwt_access_cookie_name,
    JWT_REFRESH_COOKIE_NAME=settings.jwt_refresh_cookie_name,
    JWT_TOKEN_LOCATION=["cookies"],
    JWT_COOKIE_CSRF_PROTECT=False,
    JWT_COOKIE_SECURE=False,
)

security = AuthX(config=config)
