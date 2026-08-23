from datetime import datetime, timezone
from typing import List
from uuid6 import uuid7

from app.domain.suporte.interfaces.ticket_repository import TicketRepository
from app.domain.suporte.ticket import TicketSuporte, TicketSuporteRead, TipoTicket, StatusTicket
from app.domain.suporte.dto.ticket_dtos import CriarTicketDTO, ResponderTicketDTO
from app.domain.error import DomainError

class TicketService:
    def __init__(self, repository: TicketRepository):
        self.repository = repository

    async def criar_ticket(self, usuario_id: str, dto: CriarTicketDTO) -> None:
        try:
            tipo = TipoTicket(dto.tipo)
        except ValueError:
            raise DomainError(f"Tipo de ticket inválido: {dto.tipo}")

        ticket = TicketSuporte(
            id=str(uuid7()),
            usuario_id=usuario_id,
            tipo=tipo,
            mensagem=dto.mensagem,
            status=StatusTicket.ABERTO,
            criado_em=datetime.now(timezone.utc),
            atualizado_em=datetime.now(timezone.utc)
        )
        await self.repository.save(ticket)

    async def responder_ticket(self, ticket_id: str, dto: ResponderTicketDTO) -> None:
        ticket = await self.repository.get_by_id(ticket_id)
        if not ticket:
            raise DomainError("Ticket não encontrado")
        
        try:
            status = StatusTicket(dto.status)
        except ValueError:
            raise DomainError(f"Status de ticket inválido: {dto.status}")

        ticket.resposta_admin = dto.resposta_admin
        ticket.status = status
        ticket.atualizado_em = datetime.now(timezone.utc)

        await self.repository.update(ticket)

    async def listar_meus_tickets(self, usuario_id: str) -> List[TicketSuporteRead]:
        await self.repository.mark_read_by_usuario(usuario_id)
        return await self.repository.list_by_usuario(usuario_id)

    async def listar_todos_tickets(self, status: str | None = None) -> List[TicketSuporteRead]:
        return await self.repository.list_all(status)

    async def get_badge_count_admin(self) -> int:
        return await self.repository.count_by_status(StatusTicket.ABERTO.value)

    async def get_badge_count_usuario(self, usuario_id: str) -> int:
        return await self.repository.count_by_usuario_and_status(usuario_id, StatusTicket.RESPONDIDO.value)
