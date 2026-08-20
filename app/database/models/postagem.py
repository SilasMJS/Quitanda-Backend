from sqlalchemy import Column, String, ForeignKey, DateTime, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from . import Base
from uuid6 import uuid7

class PostagemModel(Base):
    __tablename__ = "postagens"

    id = Column(String, primary_key=True, default=lambda: str(uuid7()))
    usuario_id = Column(String, ForeignKey("usuarios.id"), nullable=False)
    vendedor_id = Column(String, ForeignKey("vendedores.id"), nullable=True)
    legenda = Column(Text, nullable=False)
    imagem_url = Column(String, nullable=False)
    tipo_midia = Column(String, default="IMAGE") # IMAGE ou VIDEO
    criado_em = Column(DateTime, default=datetime.utcnow)
    ativo = Column(Boolean, default=True)

    usuario = relationship("UsuarioModel")
    vendedor = relationship("VendedorModel")
