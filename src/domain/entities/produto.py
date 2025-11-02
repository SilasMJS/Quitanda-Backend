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

    @classmethod
    def criar_produto(cls, id: int, vendedor_id: int, categoria_id: int, nome: str, status: StatusProduto, descricao: str, preco: Decimal, unidade: TipoUnidade, imagem_url: str) -> 'Produto':
        return cls(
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


    
    def delete_produto(self) -> None:
        self.status = StatusProduto.INDISPONIVEL

    def criar_resumo(self) -> str:
        return f"{self.nome} - {self.descricao[:30]}..."
