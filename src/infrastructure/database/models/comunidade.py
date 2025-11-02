from infrastructure.database.config import Base
from sqlalchemy import UUID, String, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects import postgresql
from datetime import datetime

from domain.entities.comunidade import TipoComunidade

class Comunidade(Base):
    __tablename__ = 'comunidades'
    
    id: Mapped[str] = mapped_column(UUID())
    
    nome: Mapped[str] = mapped_column(String(60))
    descricao_curta: Mapped[str] = mapped_column(Text(200))
    descricao_longa: Mapped[str] = mapped_column(Text(250000))
    
    cor_tema: Mapped[str] = mapped_column(String(6))
    imagem_url: Mapped[str] = mapped_column(String())
    
    tipo: Mapped[TipoComunidade] = mapped_column(postgresql.ENUM(TipoComunidade), default=TipoComunidade.BAIRRO, nullable=False)
    
    created_at: Mapped[datetime] = mapped_column(DateTime())
    updated_at: Mapped[datetime] = mapped_column(DateTime())
    deleted_at: Mapped[datetime] = mapped_column(DateTime())