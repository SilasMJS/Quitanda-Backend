from pydantic import BaseModel
from typing import Optional

class Endereco(BaseModel):
    id: int
    usuario_id: Optional[int] = None
    latitude: float
    longitude: float
    cep: str
    cidade: str
    estado: str
    bairro: str
    rua: str
    numero: str
    
    def criar_endereco(self, id: int, usuario_id: Optional[int], latitude: float, longitude: float, cep: str, cidade: str, estado: str, bairro: str, rua: str, numero: str) -> 'Endereco':
        return Endereco(
            id=id,
            usuario_id=usuario_id,
            latitude=latitude,
            longitude=longitude,
            cep=cep,
            cidade=cidade,
            estado=estado,
            bairro=bairro,
            rua=rua,
            numero=numero
        )
    
    def atualizar_endereco(self, latitude: float = None, longitude: float = None, cep: str = None, cidade: str = None, estado: str = None, bairro: str = None, rua: str = None, numero: str = None) -> None:
        if latitude is not None:
            self.latitude = latitude
        if longitude is not None:
            self.longitude = longitude
        if cep is not None:
            self.cep = cep
        if cidade is not None:
            self.cidade = cidade
        if estado is not None:
            self.estado = estado
        if bairro is not None:
            self.bairro = bairro
        if rua is not None:
            self.rua = rua
        if numero is not None:
            self.numero = numero
            
    def deletar_endereco(self) -> None:
        # Lógica para deletar o endereço
        pass
