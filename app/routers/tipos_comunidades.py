from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import List
from uuid6 import uuid7

from app.database import get_db_session
from app.database.models.categorias import TipoComunidadeModel

router = APIRouter(prefix="/tipos-comunidade", tags=["tipos-comunidade"])

class TipoComunidadeBase(BaseModel):
    nome: str
    ativo: bool = True

class TipoComunidadeResponse(TipoComunidadeBase):
    id: str

    class Config:
        from_attributes = True

@router.get("", response_model=List[TipoComunidadeResponse])
async def listar_tipos_comunidade(session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(TipoComunidadeModel))
    tipos = result.scalars().all()
    return tipos

@router.post("", response_model=TipoComunidadeResponse)
async def criar_tipo_comunidade(tipo: TipoComunidadeBase, session: AsyncSession = Depends(get_db_session)):
    novo_tipo = TipoComunidadeModel(
        id=str(uuid7()),
        nome=tipo.nome,
        ativo=tipo.ativo
    )
    session.add(novo_tipo)
    await session.commit()
    await session.refresh(novo_tipo)
    return novo_tipo

@router.delete("/{id}")
async def deletar_tipo(id: str, session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(TipoComunidadeModel).where(TipoComunidadeModel.id == id))
    tipo = result.scalars().first()
    if tipo:
        await session.delete(tipo)
        await session.commit()
    return {"status": "ok"}

@router.put("/{id}", response_model=TipoComunidadeResponse)
async def atualizar_tipo_comunidade(id: str, tipo: TipoComunidadeBase, session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(TipoComunidadeModel).where(TipoComunidadeModel.id == id))
    t = result.scalars().first()
    if not t:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Tipo de Comunidade não encontrado")
    
    t.nome = tipo.nome
    t.ativo = tipo.ativo
    await session.commit()
    await session.refresh(t)
    return t
