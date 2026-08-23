from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import List, Optional
from uuid6 import uuid7

from app.database import get_db_session
from app.database.models.categorias import CategoriaProdutoModel

router = APIRouter(prefix="/categorias", tags=["categorias"])

class CategoriaBase(BaseModel):
    nome: str
    icone: Optional[str] = None
    ativo: bool = True

class CategoriaResponse(CategoriaBase):
    id: str

    class Config:
        from_attributes = True

@router.get("", response_model=List[CategoriaResponse])
async def listar_categorias(session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(CategoriaProdutoModel))
    categorias = result.scalars().all()
    return categorias

@router.post("", response_model=CategoriaResponse)
async def criar_categoria(categoria: CategoriaBase, session: AsyncSession = Depends(get_db_session)):
    nova_categoria = CategoriaProdutoModel(
        id=str(uuid7()),
        nome=categoria.nome,
        icone=categoria.icone,
        ativo=categoria.ativo
    )
    session.add(nova_categoria)
    await session.commit()
    await session.refresh(nova_categoria)
    return nova_categoria

@router.delete("/{id}")
async def deletar_categoria(id: str, session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(CategoriaProdutoModel).where(CategoriaProdutoModel.id == id))
    categoria = result.scalars().first()
    if categoria:
        await session.delete(categoria)
        await session.commit()
    return {"status": "ok"}

@router.put("/{id}", response_model=CategoriaResponse)
async def atualizar_categoria(id: str, categoria: CategoriaBase, session: AsyncSession = Depends(get_db_session)):
    result = await session.execute(select(CategoriaProdutoModel).where(CategoriaProdutoModel.id == id))
    cat = result.scalars().first()
    if not cat:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    
    cat.nome = categoria.nome
    cat.icone = categoria.icone
    cat.ativo = categoria.ativo
    await session.commit()
    await session.refresh(cat)
    return cat
