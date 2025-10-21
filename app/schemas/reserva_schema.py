from datetime import datetime
from enum import Enum
from pydantic import BaseModel

class StatusReserva(str, Enum):
    pendente = "pendente"
    confirmado = "confirmado"
    cancelado = "cancelado"
    

class ReservaBase(BaseModel):
    usuario_id: int
    vendedor_id: int
    data_hora: datetime
    status: StatusReserva
    valor_total: float

class ReservaCreate(ReservaBase):
    pass

class reservaResponse(ReservaBase):
    id: int

    class Config:
        orm_mode = True