from pydantic import BaseModel
from typing import List, Optional
from app.domain.enderecos.endereco import Endereco
from app.domain.vendedores.vendedor import Vendedor


class ComunidadeResumoResponse(BaseModel):
    id: str
    nome: str
    nome_slug: str
    descricao_curta: str
    descricao_longa: str | None
    cor_tema: str
    tipo_id: str | None = None
    imagem_url: str | None
    ativo: bool
    latitude: float | None = None
    longitude: float | None = None


class ComunidadeDetalheResponse(BaseModel):
    id: str
    nome: str
    nome_slug: str
    descricao_curta: str
    descricao_longa: str | None
    cor_tema: str
    tipo_id: str | None = None
    imagem_url: str | None
    ativo: bool
    endereco: Optional[Endereco] = None
    vendedores: List[Vendedor] = []
