from infrastructure.database.config import Base
from domain.aggregates.reserva import TipoPagamento, StatusPagamento

from sqlalchemy import ForeignKey, UUID, String, DECIMAL, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects import postgresql
from .reserva import Reserva

class Pagamento(Base):
    __tablename__ = 'pagamentos'
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    reserva_id: Mapped[str] = mapped_column(ForeignKey(Reserva.id), nullable=False)
    
    data_hora: Mapped[DateTime] = mapped_column(DateTime(), nullable=False)
    valor: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    tipo: Mapped[TipoPagamento] = mapped_column(postgresql.ENUM(TipoPagamento), default=TipoPagamento.DINHEIRO, nullable=False)
    status: Mapped[StatusPagamento] = mapped_column(postgresql.ENUM(StatusPagamento), default=StatusPagamento.PENDENTE, nullable=False)
    
    