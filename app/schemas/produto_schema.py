from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel

class TipoUnidade(str, Enum):
    kg = "kg"
    unidade = "unidade"
    litro = "litro"
    pacote = "pacote"
    caixa = "caixa"
    maco = "maco"
    fardo = "fardo"
    bandeja = "bandeja"
    
class StatusProduto(str, Enum):
    disponivel = "disponivel"
    indisponivel = "indisponivel"
    esgotado = "esgotado"
    
class ProdutoBase(BaseModel):
    nome: str
    status: StatusProduto
    descricao: Optional[str] = None
    preco: float
    unidade: TipoUnidade
    imagem_url: Optional[str] = None
    vendedor_id: int
    categoria_id: int
    
class ProdutoCreate(ProdutoBase):
    pass

class ProdutoResponse(ProdutoBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None

    class Config:
        orm_mode = True