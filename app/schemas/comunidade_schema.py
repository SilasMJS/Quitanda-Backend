from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel

class TipoComunidade(str, Enum):
    feira = "feira"
    mercado = "mercado"
    bairro = "bairro"
    condominio = "condominio"
    outro = "outro"
    
class ComunidadeBase(BaseModel):
    nome: str
    descricao_curta: Optional[str] = None
    descricao_longa: Optional[str] = None
    cor_tema: Optional[str] = None
    imagem_url: Optional[str] = None
    tipo: TipoComunidade
    endereco_id: int
    
class comunidadeCreate(ComunidadeBase):
    pass

class ComunidadeResponse(ComunidadeBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None

    class Config:
        orm_mode = True
        