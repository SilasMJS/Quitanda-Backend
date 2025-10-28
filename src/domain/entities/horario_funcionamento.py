from enum import Enum
from pydantic import BaseModel
from datetime import time, datetime

class DiaSemana(str, Enum):
    DOMINGO = "domingo"
    SEGUNDA = "segunda"
    TERCA = "terca"
    QUARTA = "quarta"
    QUINTA = "quinta"
    SEXTA = "sexta"
    SABADO = "sabado"

class HorarioFuncionamento(BaseModel):
    id: int
    vendedor_id: int
    dia_semana: DiaSemana
    hora_abertura: time
    hora_fechamento: time
    todo_tempo: bool

    def criar_horario_funcionamento(self, id: int, vendedor_id: int, dia_semana: DiaSemana, hora_abertura: time, hora_fechamento: time, todo_tempo: bool) -> 'HorarioFuncionamento':
        return HorarioFuncionamento(
            id=id,
            vendedor_id=vendedor_id,
            dia_semana=dia_semana,
            hora_abertura=hora_abertura,
            hora_fechamento=hora_fechamento,
                        todo_tempo=todo_tempo
                    )
                
                def emFuncionamento(self, agora: datetime) -> bool:
                    if self.todo_tempo:
                        return True
                    
                    dias_semana_map = {
                        DiaSemana.DOMINGO: 6,
                        DiaSemana.SEGUNDA: 0,
                        DiaSemana.TERCA: 1,
                        DiaSemana.QUARTA: 2,
                        DiaSemana.QUINTA: 3,
                        DiaSemana.SEXTA: 4,
                        DiaSemana.SABADO: 5,
                    }
                    
                    if dias_semana_map.get(self.dia_semana) != agora.weekday():
                        return False
            
                    hora_atual = agora.time()
                    return self.hora_abertura <= hora_atual <= self.hora_fechamento
                
                def deletar_horario_funcionamento(self) -> None:
        # Lógica para deletar o horário de funcionamento
        pass