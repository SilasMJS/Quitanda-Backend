from infrastructure.database.config import Base

from sqlalchemy import ForeignKey, UUID, DateTime, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects import postgresql
from .usuario import Usuario
from .vendedor import Vendedor
from .produto import Produto

from domain.aggregates.reserva import StatusReserva


class Reserva(Base):
    __tablename__ = "reservas"
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    usuario_id: Mapped[str] = mapped_column(ForeignKey(Usuario.id), nullable=False)
    vendedor_id: Mapped[str] = mapped_column(ForeignKey(Vendedor.usuario_id), nullable=False)
    
    data_hora: Mapped[DateTime] = mapped_column(DateTime(), nullable=False)
    status: Mapped[StatusReserva] = mapped_column(postgresql.ENUM(StatusReserva), nullable=False)
    valor_total: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)

    items: Mapped[list['ReservaItem']] = relationship(back_populates="reserva")

    
class ReservaItem(Base):
    __tablename__ = "reserva_itens"
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    reserva_id: Mapped[str] = mapped_column(ForeignKey(Reserva.id), nullable=False)
    produto_id: Mapped[str] = mapped_column(ForeignKey(Produto.id), nullable=False)
    
    quantidade: Mapped[int] = mapped_column(nullable=False)
    preco_unitario: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    preco_total: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
