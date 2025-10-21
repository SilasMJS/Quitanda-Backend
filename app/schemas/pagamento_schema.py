from datetime import datetime
from enum import Enum
from pydantic import BaseModel

class StatusPagamento(str, Enum):
    pendente = "pendente"
    pago = "pago"
    estornado = "estornado"
    
class TipoPagamento(str, Enum):
    pix = "pix"
    dinheiro = "dinheiro"
    
class PagamentoBase(BaseModel):
    reserva_id: int
    data_hora: datetime
    valor: float
    tipo: TipoPagamento
    status: StatusPagamento
    
class PagamentoCreate(PagamentoBase):
    pass

class PagamentoResponse(PagamentoBase):
    id: int

    class Config:
        orm_mode = True