from infrastructure.database.config import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UUID, DECIMAL, ForeignKey, DateTime
from sqlalchemy.dialects import postgresql
from datetime import datetime

from .vendedor import Vendedor
from .categoria import Categoria
from domain.entities.produto import TipoUnidade, StatusProduto

class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    vendedor_id: Mapped[str] = mapped_column(ForeignKey(Vendedor.usuario_id), nullable=False)
    categoria_id: Mapped[str] = mapped_column(ForeignKey(Categoria.id), nullable=False)
    
    nome: Mapped[str] = mapped_column(String(150), nullable=False)
    descricao: Mapped[str] = mapped_column(String(500), nullable=True)
    preco: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    imagem_url: Mapped[str] = mapped_column(String(255), nullable=True)
    unidade: Mapped[TipoUnidade] = mapped_column(postgresql.ENUM(TipoUnidade), nullable=False)
    status: Mapped[StatusProduto] = mapped_column(postgresql.ENUM(StatusProduto), nullable=False, default=StatusProduto.DISPONIVEL)
    
    deleted_at: Mapped[datetime] = mapped_column(DateTime())
    created_at: Mapped[datetime] = mapped_column(DateTime(), default=datetime.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(), default=datetime.now(), onupdate=datetime.now())
    