from datetime import datetime, timezone
from typing import List
from uuid6 import uuid7

from app.domain.atividades.atividade import Atividade, TipoAtividade
from app.domain.atividades.interfaces.atividade_repository import AtividadeRepository


class AtividadeService:
    def __init__(self, repository: AtividadeRepository):
        self.repository = repository

    async def registrar(self, tipo: TipoAtividade, mensagem: str) -> None:
        atividade = Atividade(
            id=str(uuid7()),
            tipo=tipo,
            mensagem=mensagem,
            criado_em=datetime.now(timezone.utc),
        )
        await self.repository.save(atividade)

    async def listar_recentes(self, limit: int = 10) -> List[Atividade]:
        return await self.repository.list_recentes(limit)
