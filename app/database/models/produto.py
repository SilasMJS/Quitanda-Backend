

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

from . import Base
from app.domain.produtos.produto import TipoUnidade
from .categorias import CategoriaProdutoModel


class ProdutoModel(Base):
    __tablename__ = "produtos"

    id: Mapped[str] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    descricao: Mapped[str] = mapped_column(nullable=False)
    categoria_id: Mapped[str | None] = mapped_column(ForeignKey("categorias_produtos.id"), nullable=True)
    categoria_obj: Mapped["CategoriaProdutoModel"] = relationship()
    tipo_unidade: Mapped[TipoUnidade] = mapped_column("unidade_medida", nullable=False)
    imagem_url: Mapped[str] = mapped_column(nullable=True)