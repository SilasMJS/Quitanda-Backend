from pydantic import BaseModel


class Endereco(BaseModel):
    id: str
    usuario_id: str | None
    comunidade_id: str | None
    vendedor_id: str | None = None
    latitude: float | None
    longitude: float | None
    cep: str
    cidade: str
    rua: str
    numero: str
    bairro: str
    estado: str
