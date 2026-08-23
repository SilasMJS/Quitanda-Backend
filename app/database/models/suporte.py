from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime, func
from datetime import datetime, timezone

from . import Base
from app.domain.suporte.ticket import TipoTicket, StatusTicket

class TicketSuporteModel(Base):
    __tablename__ = "tickets_suporte"

    id: Mapped[str] = mapped_column(primary_key=True)
    usuario_id: Mapped[str] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    usuario: Mapped["UsuarioModel"] = relationship()
    
    tipo: Mapped[TipoTicket] = mapped_column(nullable=False)
    mensagem: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[StatusTicket] = mapped_column(nullable=False, default=StatusTicket.ABERTO)
    resposta_admin: Mapped[str | None] = mapped_column(nullable=True)
    
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now(), nullable=False)
    atualizado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=func.now(), onupdate=func.now(), nullable=False)
