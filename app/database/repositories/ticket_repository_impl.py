from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.domain.suporte.interfaces.ticket_repository import TicketRepository
from app.domain.suporte.ticket import TicketSuporte, TicketSuporteRead
from app.database.models.suporte import TicketSuporteModel
from app.database.models.usuario import UsuarioModel

class TicketRepositoryImpl(TicketRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, ticket: TicketSuporte) -> None:
        model = TicketSuporteModel(
            id=ticket.id,
            usuario_id=ticket.usuario_id,
            tipo=ticket.tipo,
            mensagem=ticket.mensagem,
            status=ticket.status,
            resposta_admin=ticket.resposta_admin,
            criado_em=ticket.criado_em,
            atualizado_em=ticket.atualizado_em
        )
        self.session.add(model)
        await self.session.commit()

    async def get_by_id(self, ticket_id: str) -> TicketSuporte | None:
        result = await self.session.execute(
            select(TicketSuporteModel).where(TicketSuporteModel.id == ticket_id)
        )
        model = result.scalar_one_or_none()
        if not model:
            return None
        return TicketSuporte(
            id=model.id,
            usuario_id=model.usuario_id,
            tipo=model.tipo,
            mensagem=model.mensagem,
            status=model.status,
            resposta_admin=model.resposta_admin,
            criado_em=model.criado_em,
            atualizado_em=model.atualizado_em
        )

    async def update(self, ticket: TicketSuporte) -> None:
        result = await self.session.execute(
            select(TicketSuporteModel).where(TicketSuporteModel.id == ticket.id)
        )
        model = result.scalar_one_or_none()
        if model:
            model.status = ticket.status
            model.resposta_admin = ticket.resposta_admin
            model.atualizado_em = ticket.atualizado_em
            await self.session.commit()

    async def list_by_usuario(self, usuario_id: str) -> List[TicketSuporteRead]:
        result = await self.session.execute(
            select(TicketSuporteModel, UsuarioModel)
            .join(UsuarioModel, TicketSuporteModel.usuario_id == UsuarioModel.id)
            .where(TicketSuporteModel.usuario_id == usuario_id)
            .order_by(TicketSuporteModel.criado_em.desc())
        )
        return [
            TicketSuporteRead(
                id=ticket.id,
                usuario_id=ticket.usuario_id,
                usuario_nome=usuario.nome,
                usuario_email=usuario.email,
                tipo=ticket.tipo.value,
                mensagem=ticket.mensagem,
                status=ticket.status.value,
                resposta_admin=ticket.resposta_admin,
                criado_em=ticket.criado_em,
                atualizado_em=ticket.atualizado_em
            )
            for ticket, usuario in result.all()
        ]

    async def list_all(self, status: str | None = None) -> List[TicketSuporteRead]:
        query = select(TicketSuporteModel, UsuarioModel).join(UsuarioModel, TicketSuporteModel.usuario_id == UsuarioModel.id)
        if status:
            query = query.where(TicketSuporteModel.status == status)
        query = query.order_by(TicketSuporteModel.criado_em.desc())
        
        result = await self.session.execute(query)
        return [
            TicketSuporteRead(
                id=ticket.id,
                usuario_id=ticket.usuario_id,
                usuario_nome=usuario.nome,
                usuario_email=usuario.email,
                tipo=ticket.tipo.value,
                mensagem=ticket.mensagem,
                status=ticket.status.value,
                resposta_admin=ticket.resposta_admin,
                criado_em=ticket.criado_em,
                atualizado_em=ticket.atualizado_em
            )
            for ticket, usuario in result.all()
        ]
    async def count_by_status(self, status: str) -> int:
        from sqlalchemy import func
        result = await self.session.execute(
            select(func.count(TicketSuporteModel.id)).where(TicketSuporteModel.status == status)
        )
        return result.scalar() or 0

    async def count_by_usuario_and_status(self, usuario_id: str, status: str) -> int:
        from sqlalchemy import func
        result = await self.session.execute(
            select(func.count(TicketSuporteModel.id))
            .where(TicketSuporteModel.usuario_id == usuario_id)
            .where(TicketSuporteModel.status == status)
        )
        return result.scalar() or 0

    async def mark_read_by_usuario(self, usuario_id: str) -> None:
        from sqlalchemy import update
        await self.session.execute(
            update(TicketSuporteModel)
            .where(
                TicketSuporteModel.usuario_id == usuario_id,
                TicketSuporteModel.status == "respondido"
            )
            .values(status="resolvido")
        )
        await self.session.commit()
