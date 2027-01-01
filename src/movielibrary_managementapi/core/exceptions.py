
from fastapi import Request, status, FastAPI
from fastapi.responses import JSONResponse


class RatingLookupError(Exception):
    pass

class AppError(Exception):
    """500 Base class for application errors intended for global exception handling."""
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR

    def __init__(self, message: str ="Error occured."):
        super().__init__(message)
        self.message = message




def register_api_exception_handlers(app: FastAPI):
 
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        
        headers = None
        
        if isinstance(exc, AuthenticationError):
            headers = {"WWW-AUthenticate": "Bearer"}

        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message},
            headers= headers
        )


class AuthenticationError(AppError):
    status_code = status.HTTP_401_UNAUTHORIZED 
    
class AccessTokenExpiredError(AuthenticationError):
    pass

class AccessTokenInvalidError(AuthenticationError):
    pass

class ReferenceNotFoundError(AppError):
    status_code = status.HTTP_404_NOT_FOUND

class AuthorizationError(AppError):
    status_code = status.HTTP_403_FORBIDDEN
    
class UniqueConstraintError(AppError):
    status_code = status.HTTP_409_CONFLICT
    
class ForeignKeyConstraintError(AppError):
    pass
    
class DatabaseUnavailableError(AppError):
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    
class DatabaseError(AppError):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    
    
    
    
    