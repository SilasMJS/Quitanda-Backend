from pydantic import BaseModel, EmailStr


class UsuarioPublicResponse(BaseModel):
    id: str
    nome: str
    email: EmailStr | None
    telefone: str
    tipo: str
    imagem_url: str | None = None
    ativo: bool
    cadastro_completo: bool
