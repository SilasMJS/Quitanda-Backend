from pydantic import BaseModel
from typing import Optional


class ProdutoResponse(BaseModel):
    id: str
    nome: str
    descricao: str
    tipo_unidade: str
    categoria: Optional[str] = None
    imagem_url: Optional[str] = None
