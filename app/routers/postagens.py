from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.dependencies import get_db_session, get_current_user
from app.database.models.postagem import PostagemModel
from app.database.models.usuario import UsuarioModel
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/postagens", tags=["postagens"])

class PostagemCreate(BaseModel):
    legenda: str
    imagem_url: str
    tipo_midia: str = "IMAGE"

class PostagemUpdate(BaseModel):
    legenda: str | None = None
    imagem_url: str | None = None
    tipo_midia: str | None = None

class PostagemResponse(BaseModel):
    id: str
    usuario_id: str
    legenda: str
    imagem_url: str
    tipo_midia: str
    criado_em: datetime
    usuario_nome: str

    class Config:
        from_attributes = True

@router.post("/", response_model=PostagemResponse)
async def criar_postagem(
    body: PostagemCreate,
    current_user: Annotated[UsuarioModel, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db_session)
):
    nova_post = PostagemModel(
        usuario_id=current_user.id,
        legenda=body.legenda,
        imagem_url=body.imagem_url,
        tipo_midia=body.tipo_midia
    )
    db.add(nova_post)
    await db.commit()
    await db.refresh(nova_post)
    
    return PostagemResponse(
        id=nova_post.id,
        usuario_id=current_user.id,
        legenda=nova_post.legenda,
        imagem_url=nova_post.imagem_url,
        tipo_midia=nova_post.tipo_midia,
        criado_em=nova_post.criado_em,
        usuario_nome=current_user.nome
    )

@router.get("/", response_model=List[PostagemResponse])
async def listar_postagens(
    db: AsyncSession = Depends(get_db_session)
):
    query = select(PostagemModel).order_by(desc(PostagemModel.criado_em)).limit(20)
    result = await db.execute(query)
    posts = result.scalars().all()
    
    response = []
    for p in posts:
        user_query = select(UsuarioModel).where(UsuarioModel.id == p.usuario_id)
        user_result = await db.execute(user_query)
        user = user_result.scalar_one_or_none()
        
        response.append(PostagemResponse(
            id=p.id,
            usuario_id=p.usuario_id,
            legenda=p.legenda,
            imagem_url=p.imagem_url,
            tipo_midia=p.tipo_midia,
            criado_em=p.criado_em,
            usuario_nome=user.nome if user else "Usuário"
        ))
    return response

@router.get("/me", response_model=List[PostagemResponse])
async def listar_minhas_postagens(
    current_user: Annotated[UsuarioModel, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db_session)
):
    query = select(PostagemModel).where(PostagemModel.usuario_id == current_user.id).order_by(desc(PostagemModel.criado_em))
    result = await db.execute(query)
    posts = result.scalars().all()
    
    return [PostagemResponse(
            id=p.id,
            usuario_id=current_user.id,
            legenda=p.legenda,
            imagem_url=p.imagem_url,
            tipo_midia=p.tipo_midia,
            criado_em=p.criado_em,
            usuario_nome=current_user.nome
        ) for p in posts]

@router.put("/{post_id}", response_model=PostagemResponse)
async def atualizar_postagem(
    post_id: str,
    body: PostagemUpdate,
    current_user: Annotated[UsuarioModel, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db_session)
):
    query = select(PostagemModel).where(PostagemModel.id == post_id, PostagemModel.usuario_id == current_user.id)
    result = await db.execute(query)
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Postagem não encontrada.")
    
    if body.legenda is not None: post.legenda = body.legenda
    if body.imagem_url is not None:
        if post.imagem_url and post.imagem_url != body.imagem_url:
            from app.utils.storage import deletar_imagem_storage
            deletar_imagem_storage(post.imagem_url)
        post.imagem_url = body.imagem_url
    if body.tipo_midia is not None: post.tipo_midia = body.tipo_midia
    
    await db.commit()
    await db.refresh(post)
    
    return PostagemResponse(
        id=post.id,
        usuario_id=current_user.id,
        legenda=post.legenda,
        imagem_url=post.imagem_url,
        tipo_midia=post.tipo_midia,
        criado_em=post.criado_em,
        usuario_nome=current_user.nome
    )

@router.delete("/{post_id}")
async def deletar_postagem(
    post_id: str,
    current_user: Annotated[UsuarioModel, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db_session)
):
    query = select(PostagemModel).where(PostagemModel.id == post_id, PostagemModel.usuario_id == current_user.id)
    result = await db.execute(query)
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Postagem não encontrada.")
    
    if post.imagem_url:
        from app.utils.storage import deletar_imagem_storage
        deletar_imagem_storage(post.imagem_url)
        
    await db.delete(post)
    await db.commit()
    return {"message": "Postagem removida"}
