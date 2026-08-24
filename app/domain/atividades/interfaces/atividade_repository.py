from abc import ABC, abstractmethod
from typing import List

from app.domain.atividades.atividade import Atividade


class AtividadeRepository(ABC):
    @abstractmethod
    async def save(self, atividade: Atividade) -> None:
        pass

    @abstractmethod
    async def list_recentes(self, limit: int) -> List[Atividade]:
        pass
