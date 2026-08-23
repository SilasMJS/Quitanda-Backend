from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
from app.domain.comunidades.types.tipo_comunidade import TipoComunidade
from app.domain.enderecos.endereco import Endereco
from app.domain.vendedores.vendedor import Vendedor


class Comunidade(BaseModel):
    id: str
    nome: str
    nome_slug: str = Field(..., description="Versão do nome formatada para URLs, sem espaços e caracteres especiais")
    descricao_longa: str | None
    descricao_curta: str
    cor_tema: str = Field(default="#059669")
    tipo_id: str | None = None
    imagem_url: str | None
    ativo: bool = Field(default=False)
    endereco: Optional[Endereco] = None
    vendedores: List[Vendedor] = Field(default_factory=list)
    