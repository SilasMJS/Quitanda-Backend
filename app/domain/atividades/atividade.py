from pydantic import BaseModel
from enum import Enum
from datetime import datetime


class TipoAtividade(str, Enum):
    VENDEDOR_CRIADO = "VENDEDOR_CRIADO"
    COMUNIDADE_CRIADA = "COMUNIDADE_CRIADA"
    PRODUTO_CRIADO = "PRODUTO_CRIADO"


class Atividade(BaseModel):
    id: str
    tipo: TipoAtividade
    mensagem: str
    criado_em: datetime
