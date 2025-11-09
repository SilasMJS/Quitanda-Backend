from infrastructure.database.config import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UUID, String, DECIMAL, ForeignKey
from .usuario import Usuario

class Endereco(Base):
    __tablename__ = 'enderecos'
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    usuario_id: Mapped[str] = mapped_column(ForeignKey(Usuario.id), nullable=True)
    
    latitude: Mapped[float] = mapped_column(DECIMAL(10, 8), nullable=False)
    longitude: Mapped[float] = mapped_column(DECIMAL(10, 8), nullable=False)
    cep: Mapped[str] = mapped_column(String(8))
    cidade: Mapped[str] = mapped_column(String(80))
    rua: Mapped[str] = mapped_column(String(120))
    numero: Mapped[str] = mapped_column(String(20), nullable=True)
    bairro: Mapped[str] = mapped_column(String(80))
    estado: Mapped[str] = mapped_column(String(100))