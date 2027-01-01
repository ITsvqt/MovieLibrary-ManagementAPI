from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    db_host: str
    db_port: int = 3306      #default val
    db_user: str
    db_password: SecretStr
    db_name: str

    secret_key: SecretStr
    algorithm: str = "HS256" #default val
    access_token_expire_minutes: int = 30
    
    
    omdb_api_key: SecretStr

    # .env lives in the repo root; resolve it from this file so the working directory doesn't matter
    model_config = SettingsConfigDict(env_file=Path(__file__).resolve().parent.parent.parent.parent / ".env")

settings = Settings()