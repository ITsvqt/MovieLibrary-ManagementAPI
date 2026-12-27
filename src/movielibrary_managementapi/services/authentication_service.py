
from repositories import authentication_repository
from core.exceptions import AuthenticationError
from core.security import verify_password, create_access_token

def login(username: str, password: str) -> str:
    
    failed_login = AuthenticationError("Invalid login credentials.")
    
    user_data = authentication_repository.get_user_by_username(username)
    
    if user_data is None:
        raise failed_login
    
    user_id, username, password_hash, user_role = user_data
    
    if not verify_password(password, password_hash):
        raise failed_login
    
    jwt_token = create_access_token(user_id, username, user_role)
    
    return jwt_token