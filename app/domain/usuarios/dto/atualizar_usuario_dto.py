from pydantic import BaseModel
from typing import Optional

class AtualizarUsuarioDTO(BaseModel):
    nome: Optional[str] = None
    imagem_url: Optional[str] = None
    push_token: Optional[str] = None
