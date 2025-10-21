from typing import Optional
from pydantic import BaseModel

class VendedorBase(BaseModel):
    nome_fantasia: str
    whatsapp: str
    descricao: Optional[str] = None
    chave_pix: Optional[str] = None
    comunidade_id: int

class VendedorCreate(VendedorBase):
    usuario_id: int

class VendedorResponse(VendedorBase):
    id: int
    usuario_id: int

    class Config:
        orm_mode = True