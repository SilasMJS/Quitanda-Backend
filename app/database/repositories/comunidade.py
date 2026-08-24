


from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database.models.comunidade import ComunidadeModel
from app.domain.comunidades.comunidade import Comunidade
from app.domain.comunidades.interfaces.comunidade_repository import ComunidadeRepository
from sqlalchemy.ext.asyncio import AsyncSession

class ComunidadeRepositoryImpl(ComunidadeRepository):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def update(self, comunidade: Comunidade) -> None:
        model = await self.session.get(ComunidadeModel, comunidade.id)
        if model:
            # endereco/vendedores sao relacionamentos do SQLAlchemy, nao colunas:
            # atribuir os dicts/listas retornados por model_dump() diretamente quebra o ORM.
            for k, v in comunidade.model_dump(exclude={"endereco", "vendedores"}).items():
                setattr(model, k, v)
            await self.session.commit()

    async def save(self, comunidade: Comunidade) -> None:
        self.session.add(ComunidadeModel(**comunidade.model_dump()))
        await self.session.commit()

    async def find_by_id(self, comunidade_id: str) -> Comunidade | None:
        result = await self.session.execute(
            select(ComunidadeModel)
            .options(
                selectinload(ComunidadeModel.endereco),
                selectinload(ComunidadeModel.vendedores)
            )
            .where(ComunidadeModel.id == comunidade_id)
        )
        comunidade_model = result.scalars().first()
        if not comunidade_model:
            return None
        return Comunidade.model_validate(comunidade_model, from_attributes=True)

    async def find_all_active(self) -> list[Comunidade]:
        result = await self.session.execute(
            select(ComunidadeModel)
            .options(
                selectinload(ComunidadeModel.endereco),
                selectinload(ComunidadeModel.vendedores)
            )
            .where(ComunidadeModel.ativo == True)
        )
        return [Comunidade.model_validate(c, from_attributes=True) for c in result.scalars().all()]