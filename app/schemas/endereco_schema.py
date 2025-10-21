from pydantic import BaseModel

class EnderecoBase(BaseModel):
    latitude: float
    longitude: float
    cep: str
    cidade: str
    rua: str
    numero: str
    bairro: str
    estado: str
    
class EnderecoCreate(EnderecoBase):
    usuario_id: int
    
class EnderecoResponse(EnderecoBase):
    id: int
    usuario_id: int

    class Config:
        orm_mode = True