from sqlalchemy.orm import Mapped, mapped_column
from . import Base

class CategoriaProdutoModel(Base):
    __tablename__ = "categorias_produtos"
    
    id: Mapped[str] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    icone: Mapped[str | None] = mapped_column(nullable=True)
    ativo: Mapped[bool] = mapped_column(nullable=False, default=True)


class TipoComunidadeModel(Base):
    __tablename__ = "tipos_comunidades"
    
    id: Mapped[str] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    ativo: Mapped[bool] = mapped_column(nullable=False, default=True)
