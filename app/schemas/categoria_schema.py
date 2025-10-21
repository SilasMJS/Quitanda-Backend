from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class CategoriaBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    
class CategoriaCreate(CategoriaBase):
    pass

class CategoriaResponse(CategoriaBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    
    class Config:
        orm_mode = True