

from app.domain.atividades.atividade import TipoAtividade
from app.domain.atividades.atividade_service import AtividadeService
from app.domain.produtos.dto.criar_produto_dto import CriarProdutoDTO
from app.domain.produtos.interfaces.produto_repository import ProdutoRepository
from app.domain.produtos.produto import Produto
from app.domain.error import DomainError
from uuid6 import uuid7


class ProdutoService:
    def __init__(self, produto_repository: ProdutoRepository, atividade_service: AtividadeService):
        self.produto_repository = produto_repository
        self.atividade_service = atividade_service


    async def criar_produto(self, produto_dto: CriarProdutoDTO) -> Produto:
        produto = Produto(
            id=str(uuid7()),
            nome=produto_dto["nome"],
            descricao=produto_dto["descricao"],
            tipo_unidade=produto_dto["tipo_unidade"],
            categoria_id=produto_dto.get("categoria_id"),
            imagem_url=produto_dto.get("imagem_url"),
        )

        await self.produto_repository.save(produto)
        await self.atividade_service.registrar(
            TipoAtividade.PRODUTO_CRIADO,
            f"Novo produto no catálogo: {produto.nome}",
        )

        return produto

    async def get_produto_por_id(self, produto_id: str) -> Produto:
        produto = await self.produto_repository.find_by_id(produto_id)
        if not produto:
            raise DomainError("Produto nao encontrado", code=404)
        return produto

    async def listar_produtos(self) -> list[Produto]:
        return await self.produto_repository.find_all()
        
    async def atualizar_produto(self, produto_id: str, produto_dto: dict) -> Produto:
        produto = await self.get_produto_por_id(produto_id)
        if "nome" in produto_dto: produto.nome = produto_dto["nome"]
        if "descricao" in produto_dto: produto.descricao = produto_dto["descricao"]
        if "tipo_unidade" in produto_dto: produto.tipo_unidade = produto_dto["tipo_unidade"]
        if "categoria_id" in produto_dto: produto.categoria_id = produto_dto["categoria_id"]
        if "imagem_url" in produto_dto: produto.imagem_url = produto_dto["imagem_url"]
        
        await self.produto_repository.update(produto)
        return produto

    async def deletar_produto(self, produto_id: str) -> None:
        await self.get_produto_por_id(produto_id)
        await self.produto_repository.delete(produto_id)
