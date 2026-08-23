from abc import ABC, abstractmethod
from typing import List

from app.domain.suporte.ticket import TicketSuporte, TicketSuporteRead

class TicketRepository(ABC):
    @abstractmethod
    async def save(self, ticket: TicketSuporte) -> None:
        pass

    @abstractmethod
    async def get_by_id(self, ticket_id: str) -> TicketSuporte | None:
        pass

    @abstractmethod
    async def update(self, ticket: TicketSuporte) -> None:
        pass

    @abstractmethod
    async def list_by_usuario(self, usuario_id: str) -> List[TicketSuporteRead]:
        pass

    @abstractmethod
    async def list_all(self, status: str | None = None) -> List[TicketSuporteRead]:
        pass

    @abstractmethod
    async def count_by_status(self, status: str) -> int:
        pass

    @abstractmethod
    async def count_by_usuario_and_status(self, usuario_id: str, status: str) -> int:
        pass

    @abstractmethod
    async def mark_read_by_usuario(self, usuario_id: str) -> None:
        pass
