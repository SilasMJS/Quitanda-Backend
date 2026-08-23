

from typing import Annotated, TypedDict, Optional
from pydantic import Field
from app.domain.produtos.produto import TipoUnidade


class CriarProdutoDTO(TypedDict): 
    nome: Annotated[str, Field(..., min_length=1, max_length=255)]
    descricao: Annotated[str, Field(..., min_length=1, max_length=255)]
    tipo_unidade: Annotated[TipoUnidade, Field(...)]
    categoria_id: Optional[str]
    imagem_url: Optional[str]

class AtualizarProdutoDTO(TypedDict, total=False):
    nome: Annotated[str, Field(min_length=1, max_length=255)]
    descricao: Annotated[str, Field(min_length=1, max_length=255)]
    tipo_unidade: TipoUnidade
    categoria_id: Optional[str]
    imagem_url: Optional[str]
