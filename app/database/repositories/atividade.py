from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.domain.atividades.interfaces.atividade_repository import AtividadeRepository
from app.domain.atividades.atividade import Atividade
from app.database.models.atividade import AtividadeModel


class AtividadeRepositoryImpl(AtividadeRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, atividade: Atividade) -> None:
        model = AtividadeModel(
            id=atividade.id,
            tipo=atividade.tipo,
            mensagem=atividade.mensagem,
            criado_em=atividade.criado_em,
        )
        self.session.add(model)
        await self.session.commit()

    async def list_recentes(self, limit: int) -> List[Atividade]:
        result = await self.session.execute(
            select(AtividadeModel)
            .order_by(AtividadeModel.criado_em.desc())
            .limit(limit)
        )
        return [
            Atividade(
                id=model.id,
                tipo=model.tipo,
                mensagem=model.mensagem,
                criado_em=model.criado_em,
            )
            for model in result.scalars().all()
        ]
