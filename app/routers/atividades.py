from typing import Annotated
from fastapi import APIRouter, Depends

from app.dependencies import get_atividade_service, get_current_user
from app.domain.atividades.atividade_service import AtividadeService
from app.domain.auth.decorators.authorization import require_roles
from app.domain.usuarios.usuario import ETipoUsuario, Usuario


class AtividadesRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prefix="/atividades", tags=["atividades"], **kwargs)
        self.registrar_rotas()

    def registrar_rotas(self):

        @self.get("/", description="Lista as atividades recentes do sistema (novos vendedores, comunidades e produtos)")
        @require_roles([ETipoUsuario.ADMIN])
        async def listar_recentes(
            current_user: Annotated[Usuario, Depends(get_current_user)],
            atividade_service: Annotated[AtividadeService, Depends(get_atividade_service)],
        ):
            atividades = await atividade_service.listar_recentes(limit=10)
            return [a.model_dump(mode="json") for a in atividades]
