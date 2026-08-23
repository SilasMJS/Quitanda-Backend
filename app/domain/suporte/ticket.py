from pydantic import BaseModel
from enum import Enum
from datetime import datetime

class TipoTicket(str, Enum):
    SUGESTAO_PRODUTO = "sugestao_produto"
    DUVIDA = "duvida"
    BUG = "bug"
    OUTRO = "outro"

class StatusTicket(str, Enum):
    ABERTO = "aberto"
    RESPONDIDO = "respondido"
    RESOLVIDO = "resolvido"

class TicketSuporte(BaseModel):
    id: str
    usuario_id: str
    tipo: TipoTicket
    mensagem: str
    status: StatusTicket
    resposta_admin: str | None = None
    criado_em: datetime
    atualizado_em: datetime

class TicketSuporteRead(BaseModel):
    id: str
    usuario_id: str
    usuario_nome: str | None = None
    usuario_email: str | None = None
    tipo: str
    mensagem: str
    status: str
    resposta_admin: str | None = None
    criado_em: datetime
    atualizado_em: datetime
