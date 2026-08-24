from typing import Annotated

from fastapi import APIRouter, Body, Depends

from app.dependencies import (
    get_comunidade_service,
    get_pedido_service,
    get_vendedor_service,
)
from app.domain.comunidades.comunidade_service import ComunidadeService
from app.domain.pedidos.dto.criar_pedido_publico_dto import CriarPedidoPublicoDTO
from app.domain.pedidos.pedido_service import PedidoService
from app.domain.vendedores.vendedor_service import VendedorService
from app.http.mappers.comunidades import map_comunidade_detalhe, map_comunidade_resumo
from app.http.mappers.pedidos import map_pedido

PublicWebRouter = APIRouter(prefix="/public", tags=["Front Web (Rotas Públicas)"])


@PublicWebRouter.get("/comunidades", description="Lista todas as comunidades (Front-Web)")
async def listar_comunidades_publico(
    comunidade_service: Annotated[ComunidadeService, Depends(get_comunidade_service)],
):
    comunidades = await comunidade_service.listar_todas_ativas()
    return [map_comunidade_resumo(c).model_dump(mode="json") for c in comunidades]


@PublicWebRouter.get("/comunidades/{comunidade_id}", description="Detalhes da comunidade e vendedores")
async def obter_comunidade_publico(
    comunidade_id: str,
    comunidade_service: Annotated[ComunidadeService, Depends(get_comunidade_service)],
):
    comunidade = await comunidade_service.get_comunidade_por_id(comunidade_id)
    return map_comunidade_detalhe(comunidade).model_dump(mode="json")


@PublicWebRouter.get("/comunidades/{comunidade_id}/produtos", description="Catálogo de produtos da comunidade")
async def listar_produtos_comunidade_publico(
    comunidade_id: str,
    comunidade_service: Annotated[ComunidadeService, Depends(get_comunidade_service)],
    vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
):
    await comunidade_service.get_comunidade_por_id(comunidade_id)
    produtos = await vendedor_service.get_catalogo_produtos_por_comunidade(comunidade_id)
    return [produto.model_dump(mode="json") for produto in produtos]


@PublicWebRouter.get("/produtos", description="Lista todos os produtos à venda na plataforma, de todas as comunidades")
async def listar_todos_produtos_publico(
    vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
):
    produtos = await vendedor_service.get_todos_produtos()
    return [produto.model_dump(mode="json") for produto in produtos]


@PublicWebRouter.post("/checkout", description="Realiza pedido sem login informando pagamento e retirada")
async def realizar_checkout_publico(
    body: Annotated[CriarPedidoPublicoDTO, Body()],
    pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
):
    pedidos = await pedido_service.criar_pedidos_publico(body)
    return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]
