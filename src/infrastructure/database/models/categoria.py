from infrastructure.database.config import Base

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UUID, DateTime
from datetime import datetime

class Categoria(Base):
    __tablename__ = "categorias"

    id: Mapped[str] = mapped_column(UUID(), primary_key=True)

    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    descricao: Mapped[str] = mapped_column(String(255), nullable=True)

    deleted_at: Mapped[datetime] = mapped_column(DateTime())
    created_at: Mapped[datetime] = mapped_column(DateTime(), default=datetime.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(), default=datetime.now(), onupdate=datetime.now())
    