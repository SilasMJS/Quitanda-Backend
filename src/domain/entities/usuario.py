from enum import Enum
from pydantic import BaseModel
from .endereco import Endereco

class UsuarioType(str, Enum):
    CLIENTE = "cliente"
    VENDEDOR = "vendedor"
    ADMIN = "admin"

class Usuario(BaseModel):
    id: int
    nome: str
    email: str
    senha_hash: str
    telefone: str
    tipo: UsuarioType
    
    @classmethod
    def criar_usuario(cls, id: int, nome: str, email: str, senha_hash: str, telefone: str, tipo: UsuarioType) -> 'Usuario':
        return cls(
            id=id,
            nome=nome,
            email=email,
            senha_hash=senha_hash,
            telefone=telefone,
            tipo=tipo
        )
    
    def cadastrar_novo_endereco(self, endereco: Endereco) -> None:
        # Lógica para cadastrar um novo endereço para o usuário
        pass
