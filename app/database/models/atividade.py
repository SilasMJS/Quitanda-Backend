from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, func
from datetime import datetime

from . import Base
from app.domain.atividades.atividade import TipoAtividade


class AtividadeModel(Base):
    __tablename__ = "atividades"

    id: Mapped[str] = mapped_column(primary_key=True)
    tipo: Mapped[TipoAtividade] = mapped_column(nullable=False)
    mensagem: Mapped[str] = mapped_column(nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now(), nullable=False)
