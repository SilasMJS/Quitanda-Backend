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
    
    def criar_comunidade(self, id: int, endereco_id: int, nome: str, descricao_curta: str, descricao_longa: str, cor_tema: str, imagem_url: str, tipo: TipoComunidade) -> 'Comunidade':
        return Comunidade(
            id=id,
            endereco_id=endereco_id,
            nome=nome,
            descricao_curta=descricao_curta,
            descricao_longa=descricao_longa,
            cor_tema=cor_tema,
            imagem_url=imagem_url,
            tipo=tipo
        )
    
    def atualizar_comunidade(self, nome: str = None, descricao_curta: str = None, descricao_longa: str = None, cor_tema: str = None, imagem_url: str = None, tipo: TipoComunidade = None) -> None:
        if nome is not None:
            self.nome = nome
        if descricao_curta is not None:
            self.descricao_curta = descricao_curta
        if descricao_longa is not None:
            self.descricao_longa = descricao_longa
        if cor_tema is not None:
            self.cor_tema = cor_tema
        if imagem_url is not None:
            self.imagem_url = imagem_url
        if tipo is not None:
            self.tipo = tipo
    
    def deletar_comunidade(self) -> None:
        # Lógica para deletar a comunidade
        pass
