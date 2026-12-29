

from typing import Any

import bcrypt
import hashlib
import base64
import jwt
from datetime import datetime, timedelta, timezone
import jwt.exceptions as jwt_exceptions

from core.config import settings
from core import exceptions


#-------------------------------------------------
# -- Password ------------------------------------
#-------------------------------------------------

def hash_password(password: str) -> str:
    """Hash a string password using SHA-256 pre-hashing and bcrypt."""
    
    prepared = _prepare_password(password)
    salt = bcrypt.gensalt() # salt is contained in the hash
    hashed = bcrypt.hashpw(prepared, salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plaintext password against a stored bcrypt hash."""
    
    prepared = _prepare_password(plain_password)
    return bcrypt.checkpw(
        prepared, hashed_password.encode("utf-8")
    )


def _prepare_password(password: str) -> bytes:
    """Return a Base64-encoded SHA-256 digest suitable for bcrypt."""
    
    raw_bytes = password.encode("utf-8") # convert password to bytes
    digest = hashlib.sha256(raw_bytes).digest() # generate 256 bits / 8 = 32 raw bytes
    return base64.b64encode(digest) # re-pack by 6 = 44 safe charecters



#------------------------------------------------
# -- JWT token ----------------------------------
#------------------------------------------------

def create_access_token(
    user_id: int,
    username: str,
    user_role: str,
    expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token with the given payload data.\n
    If expires_delta is ommited fallsback to .env - ACCESS_TOKEN_EXPIRE_MINUTES"""
    
    
    if expires_delta is not None:
        expire = _generate_utc_based_expiration_date(expires_delta)
    else:
        expire = _generate_utc_based_expiration_date(
            timedelta(minutes=settings.access_token_expire_minutes)
        )
       
    payload_data = {
        "user_id": user_id, 
        "username": username,
        "role": user_role,
        "exp": expire
    } 
    
    encoded_jwt = jwt.encode(
        payload_data,
        settings.secret_key.get_secret_value(),
        algorithm=settings.algorithm
    )
    
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """Decode and validate a JWT access token.\n
    Raises AccessTokenExpiredError if token expired\n
    Raises InvalidTokenError if token invalid.\n
    Returns tokens payload."""

    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=[settings.algorithm],
            options={"require":["user_id", "username", "role", "exp"]}
        )
        
    except jwt_exceptions.ExpiredSignatureError as e:
        raise exceptions.AccessTokenExpiredError("JWT access token expired!") from e
    except jwt_exceptions.InvalidTokenError as e:
        raise exceptions.AccessTokenInvalidError("Received JWT is corrupted or forged!") from e
        
    return payload


    
    
def _generate_utc_based_expiration_date(time: timedelta) -> datetime:
    """ Calculates a future expiration date and time based on the current UTC time.
    time: """
    return datetime.now(timezone.utc) + time