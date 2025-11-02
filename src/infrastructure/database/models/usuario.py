from infrastructure.database.config import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UUID, DateTime
from sqlalchemy.dialects import postgresql
from enum import Enum
from datetime import datetime


class TipoUsuario(Enum):
    CLIENTE = 'cliente',
    VENDEDOR = 'vendedor',
    ADMIN = 'admin'

class Usuario(Base):
    __tablename__ = 'usuarios'
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    nome: Mapped[str] = mapped_column(String(60))
    email: Mapped[str] = mapped_column(String(200))
    senha_hash: Mapped[str] = mapped_column(String(255))
    
    telefone: Mapped[str] = mapped_column(String())
    tipo: Mapped[TipoUsuario] = mapped_column(postgresql.ENUM(TipoUsuario), default=TipoUsuario.CLIENTE, nullable=False)
    
    created_at: Mapped[datetime] = mapped_column(DateTime())
    updated_at: Mapped[datetime] = mapped_column(DateTime())
    deleted_at: Mapped[datetime] = mapped_column(DateTime())