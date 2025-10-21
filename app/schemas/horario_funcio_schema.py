from datetime import time
from enum import Enum
from pydantic import BaseModel

class DiaSemana(str, Enum):
    domingo = "domingo"
    segunda = "segunda"
    terca = "terca"
    quarta = "quarta"
    quinta = "quinta"
    sexta = "sexta"
    sabado = "sabado"
    
class HorarioFuncioBase(BaseModel):
    vendedor_id: int
    dia_semana: DiaSemana
    hora_abertura: time
    hora_fechamento: time
    todo_tempo: bool
    
class HorarioFuncioCreate(HorarioFuncioBase):
    pass

class HorarioFuncioResponse(HorarioFuncioBase):
    id: int

    class Config:
        orm_mode = True