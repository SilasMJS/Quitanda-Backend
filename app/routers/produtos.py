from typing import Annotated

from fastapi import APIRouter, Body, Depends

from app.dependencies import get_produto_service
from app.dependencies import get_current_user
from app.domain.auth.decorators.authorization import require_roles
from app.domain.produtos.dto.criar_produto_dto import CriarProdutoDTO, AtualizarProdutoDTO
from app.domain.produtos.produto_service import ProdutoService
from app.domain.usuarios.usuario import ETipoUsuario, Usuario
from app.http.mappers.produtos import map_produto


class ProdutosRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prefix="/produtos", tags=["produtos"], **kwargs)
        self.registrar_rotas()

    def registrar_rotas(self):
        @self.get("/", description="Lista todos os produtos base")
        async def listar_produtos(
            produto_service: Annotated[ProdutoService, Depends(get_produto_service)],
        ):
            produtos = await produto_service.listar_produtos()
            return [map_produto(p).model_dump(mode="json") for p in produtos]
        @self.get("/{produto_id}", description="Busca um produto base pelo ID")
        async def obter_produto(
            produto_id: str,
            produto_service: Annotated[ProdutoService, Depends(get_produto_service)],
        ):
            produto = await produto_service.get_produto_por_id(produto_id)
            return map_produto(produto).model_dump(mode="json")


        @self.post("/", description="Cria um novo produto base")
        @require_roles([ETipoUsuario.ADMIN])
        async def criar_produto(
            body: Annotated[CriarProdutoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            produto_service: Annotated[ProdutoService, Depends(get_produto_service)],
        ):
            produto = await produto_service.criar_produto(body)
            return map_produto(produto).model_dump(mode="json")

        @self.put("/{produto_id}", description="Atualiza um produto base")
        @require_roles([ETipoUsuario.ADMIN])
        async def atualizar_produto(
            produto_id: str,
            body: Annotated[AtualizarProdutoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            produto_service: Annotated[ProdutoService, Depends(get_produto_service)],
        ):
            produto = await produto_service.atualizar_produto(produto_id, body)
            return map_produto(produto).model_dump(mode="json")

        @self.delete("/{produto_id}", description="Deleta um produto base")
        @require_roles([ETipoUsuario.ADMIN])
        async def deletar_produto(
            produto_id: str,
            current_user: Annotated[Usuario, Depends(get_current_user)],
            produto_service: Annotated[ProdutoService, Depends(get_produto_service)],
        ):
            await produto_service.deletar_produto(produto_id)
            return {"message": "Produto deletado com sucesso"}
