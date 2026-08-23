from typing import Annotated

from fastapi import APIRouter, Body, Depends

from app.dependencies import get_current_user, get_pedido_service
from app.domain.auth.decorators.authorization import require_roles
from app.domain.pedidos.dto.criar_pedido_dto import CriarPedidosDTO
from app.domain.pedidos.dto.criar_pedido_publico_dto import CriarPedidoPublicoDTO
from app.domain.pedidos.dto.recusar_pedido_dto import RecusarPedidoDTO
from app.domain.pedidos.pedido_service import PedidoService
from app.domain.usuarios.usuario import ETipoUsuario, Usuario
from app.http.mappers.pedidos import map_pedido


class PedidosRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prefix="/pedidos", tags=["pedidos"], **kwargs)
        self.registrar_rotas()

    def registrar_rotas(self):
        @self.post("/", summary="[WEB] Fazer Pedido (Logado)", description="Cria pedidos (reservas) a partir do checkout de um cliente logado.")
        @require_roles([ETipoUsuario.CLIENTE])
        async def criar_pedidos(
            body: Annotated[CriarPedidosDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedidos = await pedido_service.criar_pedidos(current_user.id, body)
            return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]

        @self.post("/publico", summary="[WEB] Fazer Pedido (Sem Conta)", description="Cria pedidos sem login e gera um usuário parcial (pré-cadastro) para o cliente associado ao telefone.")
        async def criar_pedidos_publico(
            body: Annotated[CriarPedidoPublicoDTO, Body()],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedidos = await pedido_service.criar_pedidos_publico(body)
            return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]

        @self.get("/me", description="Lista pedidos do cliente autenticado")
        @require_roles([ETipoUsuario.CLIENTE])
        async def listar_meus_pedidos(
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedidos = await pedido_service.listar_pedidos_cliente(current_user.id)
            return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]

        @self.get("/recebidos", summary="[APP] Pedidos Recebidos", description="Lista as reservas recebidas pelo vendedor autenticado para gestão na quitanda.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def listar_pedidos_recebidos(
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedidos = await pedido_service.listar_pedidos_vendedor(current_user.id)
            return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]

        @self.get("/", description="Lista todos os pedidos")
        @require_roles([ETipoUsuario.ADMIN])
        async def listar_todos_pedidos(
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedidos = await pedido_service.listar_todos()
            return [map_pedido(pedido).model_dump(mode="json") for pedido in pedidos]

        @self.get("/{pedido_id}", description="Busca pedido por ID com controle de acesso")
        async def obter_pedido_por_id(
            pedido_id: str,
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedido = await pedido_service.obter_pedido_por_id(pedido_id, current_user)
            return map_pedido(pedido).model_dump(mode="json")

        @self.put("/{pedido_id}/aprovar", summary="[APP] Aprovar Pedido", description="Vendedor aprova e confirma a reserva de um pedido pendente.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def aprovar_pedido(
            pedido_id: str,
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedido = await pedido_service.aprovar_pedido(pedido_id, current_user.id)
            return map_pedido(pedido).model_dump(mode="json")

        @self.put("/{pedido_id}/recusar", summary="[APP] Recusar Pedido", description="Vendedor recusa e cancela um pedido pendente (exige um motivo).")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def recusar_pedido(
            pedido_id: str,
            body: Annotated[RecusarPedidoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedido = await pedido_service.recusar_pedido(
                pedido_id=pedido_id,
                vendedor_usuario_id=current_user.id,
                motivo=body["motivo"],
            )
            return map_pedido(pedido).model_dump(mode="json")
        @self.put("/{pedido_id}/entregar", summary="[APP] Entregar Pedido", description="Vendedor marca que o pedido foi entregue e finalizado com sucesso.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def entregar_pedido(
            pedido_id: str,
            current_user: Annotated[Usuario, Depends(get_current_user)],
            pedido_service: Annotated[PedidoService, Depends(get_pedido_service)],
        ):
            pedido = await pedido_service.entregar_pedido(pedido_id, current_user.id)
            return map_pedido(pedido).model_dump(mode="json")
