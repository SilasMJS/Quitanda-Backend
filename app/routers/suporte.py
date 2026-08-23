from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated, List

from app.database import get_db_session
from app.domain.auth.decorators.authorization import require_roles
from app.domain.usuarios.usuario import ETipoUsuario, Usuario
from app.dependencies import get_current_user

from app.database.repositories.ticket_repository_impl import TicketRepositoryImpl
from app.domain.suporte.ticket_service import TicketService
from app.domain.suporte.dto.ticket_dtos import CriarTicketDTO, ResponderTicketDTO
from app.domain.suporte.ticket import TicketSuporteRead

router = APIRouter(prefix="/suporte", tags=["suporte"])

def get_ticket_service(db: AsyncSession = Depends(get_db_session)) -> TicketService:
    repo = TicketRepositoryImpl(db)
    return TicketService(repo)

@router.post("/", description="Cria um novo ticket de suporte (Cliente/Vendedor)")
@require_roles([ETipoUsuario.CLIENTE, ETipoUsuario.VENDEDOR, ETipoUsuario.ADMIN])
async def criar_ticket(
    dto: CriarTicketDTO,
    current_user: Annotated[Usuario, Depends(get_current_user)],
    service: Annotated[TicketService, Depends(get_ticket_service)]
):
    await service.criar_ticket(current_user.id, dto)
    return {"message": "Ticket criado com sucesso"}

@router.get("/me", description="Lista os tickets do usuário logado", response_model=List[TicketSuporteRead])
@require_roles([ETipoUsuario.CLIENTE, ETipoUsuario.VENDEDOR, ETipoUsuario.ADMIN])
async def listar_meus_tickets(
    current_user: Annotated[Usuario, Depends(get_current_user)],
    service: Annotated[TicketService, Depends(get_ticket_service)]
):
    return await service.listar_meus_tickets(current_user.id)

@router.get("/admin", description="Lista todos os tickets (Apenas Admin)", response_model=List[TicketSuporteRead])
@require_roles([ETipoUsuario.ADMIN])
async def listar_todos_tickets(
    status: str | None = Query(None, description="Filtrar por status"),
    current_user: Annotated[Usuario, Depends(get_current_user)] = None,
    service: TicketService = Depends(get_ticket_service)
):
    return await service.listar_todos_tickets(status)

@router.put("/admin/{ticket_id}/responder", description="Responde e atualiza um ticket (Apenas Admin)")
@require_roles([ETipoUsuario.ADMIN])
async def responder_ticket(
    ticket_id: str,
    dto: ResponderTicketDTO,
    current_user: Annotated[Usuario, Depends(get_current_user)],
    service: Annotated[TicketService, Depends(get_ticket_service)]
):
    await service.responder_ticket(ticket_id, dto)
    return {"message": "Ticket respondido com sucesso"}

@router.get("/badge-count", description="Retorna a contagem de badges do usuario logado")
@require_roles([ETipoUsuario.CLIENTE, ETipoUsuario.VENDEDOR, ETipoUsuario.ADMIN])
async def get_badge_count(
    current_user: Annotated[Usuario, Depends(get_current_user)],
    service: Annotated[TicketService, Depends(get_ticket_service)]
):
    count_user = await service.get_badge_count_usuario(current_user.id)
    
    if current_user.tipo == ETipoUsuario.ADMIN:
        count_admin = await service.get_badge_count_admin()
        return {"count": count_user, "admin_count": count_admin, "user_count": count_user}
    else:
        return {"count": count_user, "admin_count": 0, "user_count": count_user}
