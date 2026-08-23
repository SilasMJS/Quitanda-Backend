from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    app_name: str
    debug: bool
    database_url: str
    echo_sql: bool = True
    
    # Tornando as variáveis individuais opcionais para deploy (pois o DATABASE_URL já basta)
    postgres_db: str = ""
    postgres_user: str = ""
    postgres_password: str = ""
    postgres_port: int = 5432
    
    access_token_expire_minutes: int
    access_token_secret_key: str
    algorithm: str
    admin_secret_key: str
    
    refresh_token_expire_minutes: int
    refresh_token_secret_key: str
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
@lru_cache
def get_settings():
    return Settings() #type: ignore
