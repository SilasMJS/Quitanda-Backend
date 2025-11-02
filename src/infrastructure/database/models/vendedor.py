from infrastructure.database.config import Base
from sqlalchemy import ForeignKey, UUID, String, Text
from sqlalchemy.orm import Mapped, relationship, mapped_column

from .usuario import Usuario
from .comunidade import Comunidade

class Vendedor(Base):
    __tablename__ = 'vendedores'
    
    id: Mapped[str] = mapped_column(UUID(), primary_key=True)
    
    usuario_id: Mapped[str] = mapped_column(ForeignKey(Usuario.id))
    usuario: Mapped["Usuario"] = relationship()
    
    comunidade_id: Mapped[str] = mapped_column(ForeignKey(Comunidade.id))
    comunidade: Mapped[Comunidade] = relationship()
    
    nome_fantasia: Mapped[str] = mapped_column(String(60))
    whatsapp: Mapped[str] = mapped_column(String(13))
    descricao: Mapped[str] = mapped_column(Text())
    chave_pix: Mapped[str] = mapped_column(String(100))