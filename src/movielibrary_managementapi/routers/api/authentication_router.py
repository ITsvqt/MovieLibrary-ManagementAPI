from fastapi import APIRouter, Depends, Form
from pydantic import SecretStr


from services import authentication_service
from models.models import AuthTokenOut, UserMeOut


from core.dependencies import authenticate

authentication_router = APIRouter(prefix="/sessions", tags=["Sessions"])


@authentication_router.post(path="/", response_model=AuthTokenOut)
def login(username: str = Form(), password: SecretStr = Form()):
    
    access_token = authentication_service.login(username, password.get_secret_value())
    return AuthTokenOut(access_token = access_token)



@authentication_router.get("/me", response_model=UserMeOut)
def me(user: dict = Depends(authenticate)):
    
    return UserMeOut(username = user["username"], user_role = user["role"])