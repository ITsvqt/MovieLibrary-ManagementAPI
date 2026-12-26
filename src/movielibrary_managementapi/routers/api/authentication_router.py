from fastapi import APIRouter, Depends, Form


from services import authentication_service

from core.dependencies import authenticate
authentication_router = APIRouter(prefix="/auth")


@authentication_router.post(path="/login", response_model=dict)
def login(username = Form(), password = Form()):
    authentication_service.login(username, password)
    
    
    return {"access_token": "fake", "token_type": "bearer"}

@authentication_router.get("me")
def me(user: dict = Depends(authenticate)):
    return user