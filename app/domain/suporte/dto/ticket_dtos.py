from pydantic import BaseModel, Field

class CriarTicketDTO(BaseModel):
    tipo: str = Field(..., description="Tipo do ticket (sugestao_produto, duvida, bug, outro)")
    mensagem: str = Field(..., description="Mensagem ou descrição do ticket")

class ResponderTicketDTO(BaseModel):
    resposta_admin: str = Field(..., description="Resposta do administrador")
    status: str = Field(..., description="Novo status do ticket")
