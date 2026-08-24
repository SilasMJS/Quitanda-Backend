


from enum import Enum
from typing import Optional
from pydantic import BaseModel


class TipoUnidade(Enum):
    KG = "KG"
    UNIDADE = "UNIDADE"
    LITRO = "LITRO"
    PACOTE = "PACOTE"
    CAIXA = "CAIXA"
    MACO = "MACO"
    FARDO = "FARDO"
    BANDEJA = "BANDEJA"

class Produto(BaseModel):
    id: str
    nome: str
    descricao: str
    tipo_unidade: TipoUnidade
    categoria_id: Optional[str] = None
    imagem_url: Optional[str] = None
