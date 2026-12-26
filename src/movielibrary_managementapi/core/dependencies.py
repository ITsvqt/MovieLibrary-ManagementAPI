
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer


from core.exceptions import AuthenticationError, AuthorizationError
from core.security import decode_access_token
from models.enums import UserRole





oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)


def authenticate(token: str | None = Depends(oauth2_scheme)):
    
    if token is None:
        raise AuthenticationError("Not authenticated")
    
    return decode_access_token(token)


def require_admin(payload: dict = Depends(authenticate)):
    
    if payload.get("role") != UserRole.ADMIN:
        raise AuthorizationError("User has no right for this operation")

    return payload    
    