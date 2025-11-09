from infrastructure.database.config import Base

from sqlalchemy import ForeignKey, UUID, Time
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import Mapped, mapped_column
from domain.entities.horario_funcionamento import DiaSemana

from .vendedor import Vendedor

class HorarioFuncionamento(Base):
    __tablename__ = "horarios_funcionamento"
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    vendedor_id: Mapped[str] = mapped_column(ForeignKey(Vendedor.usuario_id))
    dia_semana: Mapped[DiaSemana] = mapped_column(postgresql.ENUM(DiaSemana), nullable=False)
    hora_abertura: Mapped[str] = mapped_column(Time(), nullable=False)
    hora_fechamento: Mapped[str] = mapped_column(Time(), nullable=False)
    todo_dia: Mapped[bool] = mapped_column(nullable=False, default=False)