from typing import Annotated
from sqlalchemy.orm import Session
from infrastructure.database.config import engine
from fastapi import Depends

def get_session():
    with Session(engine) as session:
        yield session
        
SessionDep = Annotated[Session, Depends(get_session)]