from typing import Annotated, TypedDict

from pydantic import EmailStr, Field


class CompletarCadastroSimplificadoDTO(TypedDict):
    nome: Annotated[str, Field(..., min_length=2, description="Nome completo do cliente", examples=["Cliente Convidado da Silva"])]
    telefone: Annotated[str, Field(..., description="Telefone usado no pedido sem login", examples=["11999999999"])]
    email: Annotated[EmailStr, Field(..., description="Email para concluir o cadastro", examples=["cliente.convidado@email.com"])]
    password: Annotated[str, Field(..., min_length=6, description="Senha para acesso", examples=["senha_forte123"])]
