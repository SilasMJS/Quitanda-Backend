from enum import Enum
from pydantic import BaseModel
from datetime import time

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
    
    def atualizar_horario_funcionamento(self, dia_semana: DiaSemana = None, hora_abertura: time = None, hora_fechamento: time = None, todo_tempo: bool = None) -> None:
        if dia_semana is not None:
            self.dia_semana = dia_semana
        if hora_abertura is not None:
            self.hora_abertura = hora_abertura
        if hora_fechamento is not None:
            self.hora_fechamento = hora_fechamento
        if todo_tempo is not None:
            self.todo_tempo = todo_tempo
    
    def deletar_horario_funcionamento(self) -> None:
        # Lógica para deletar o horário de funcionamento
        pass