from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    
    postgres_user: str
    postgres_pass: str
    postgres_db_name: str
    postgres_port: str
    postgres_host: str
    
    class Config:
        env_file = ".env"   


@lru_cache
def get_settings():
    return Settings() # type: ignore