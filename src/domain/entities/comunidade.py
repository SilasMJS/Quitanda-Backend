from enum import Enum
from pydantic import BaseModel

class TipoComunidade(str, Enum):
    FEIRA = "feira"
    MERCADO = "mercado"
    BAIRRO = "bairro"
    CONDOMINIO = "condominio"
    OUTRO = "outro"

class Comunidade(BaseModel):
    id: int
    endereco_id: int
    nome: str
    descricao_curta: str
    descricao_longa: str
    cor_tema: str
    imagem_url: str
    tipo: TipoComunidade
    
    @classmethod
    def criar_comunidade(cls, id: int, endereco_id: int, nome: str, descricao_curta: str, descricao_longa: str, cor_tema: str, imagem_url: str, tipo: TipoComunidade) -> 'Comunidade':
        return cls(
            id=id,
            endereco_id=endereco_id,
            nome=nome,
            descricao_curta=descricao_curta,
            descricao_longa=descricao_longa,
            cor_tema=cor_tema,
            imagem_url=imagem_url,
            tipo=tipo
        )
    

    
    def deletar_comunidade(self) -> None:
        # Lógica para deletar a comunidade
        pass
