from pydantic import BaseModel
from typing import Optional

class AtualizarComunidadeDTO(BaseModel):
    nome: Optional[str] = None
    descricao_curta: Optional[str] = None
    descricao_longa: Optional[str] = None
    tipo_id: Optional[str] = None
    cor_tema: Optional[str] = None
    imagem_url: Optional[str] = None
