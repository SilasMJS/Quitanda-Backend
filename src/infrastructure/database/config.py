from sqlalchemy import create_engine
from infrastructure.config import get_settings
from sqlalchemy.orm import DeclarativeBase

env = get_settings()

class Base(DeclarativeBase):
    pass
    
engine = create_engine(
            f"postgresql+psycopg://{env.postgres_user}:{env.postgres_pass}@{env.postgres_host}:{env.postgres_port}/{env.postgres_db_name}"
        )