from enum import Enum
from pydantic import BaseModel
from decimal import Decimal

class StatusProduto(str, Enum):
    DISPONIVEL = "disponivel"
    INDISPONIVEL = "indisponivel"
    ESGOTADO = "esgotado"

class TipoUnidade(str, Enum):
    KG = "kg"
    UNIDADE = "unidade"
    LITRO = "litro"
    PACOTE = "pacote"
    CAIXA = "caixa"
    MACO = "maco"
    FARDO = "fardo"
    BANDEJA = "bandeja"

class Produto(BaseModel):
    id: int
    vendedor_id: int
    categoria_id: int
    nome: str
    status: StatusProduto
    descricao: str
    preco: Decimal
    unidade: TipoUnidade
    imagem_url: str

    def criar_produto(self, id: int, vendedor_id: int, categoria_id: int, nome: str, status: StatusProduto, descricao: str, preco: Decimal, unidade: TipoUnidade, imagem_url: str) -> 'Produto':
        return Produto(
            id=id,
            vendedor_id=vendedor_id,
            categoria_id=categoria_id,
            nome=nome,
            status=status,
            descricao=descricao,
            preco=preco,
            unidade=unidade,
            imagem_url=imagem_url
        )

    def atualizar_produto(self, nome: str = None, status: StatusProduto = None, descricao: str = None, preco: Decimal = None, unidade: TipoUnidade = None, imagem_url: str = None) -> 'Produto':
        if nome is not None:
            self.nome = nome
        if status is not None:
            self.status = status
        if descricao is not None:
            self.descricao = descricao
        if preco is not None:
            self.preco = preco
        if unidade is not None:
            self.unidade = unidade
        if imagem_url is not None:
            self.imagem_url = imagem_url
        return self
    
    def delete_produto(self) -> None:
        self.status = StatusProduto.INDISPONIVEL

    def criar_resumo(self) -> str:
        return f"{self.nome} - {self.descricao[:30]}..."
