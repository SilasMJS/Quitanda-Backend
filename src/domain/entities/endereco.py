import math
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
    

            
            self.numero = numero
            
    def calcularDistancia(self, outroEndereco: 'Endereco') -> float:
        distancia_latitude = self.latitude - outroEndereco.latitude
        distancia_longitude = self.longitude - outroEndereco.longitude
        return math.sqrt(distancia_latitude**2 + distancia_longitude**2)
            
    def deletar_endereco(self) -> None:
        # Lógica para deletar o endereço
        pass
