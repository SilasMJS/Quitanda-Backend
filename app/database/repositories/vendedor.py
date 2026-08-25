from sqlalchemy import case, exists, select
from app.database.models.comunidade import HorarioFuncionamentoModel, ProdutoVendedorModel, VendedorModel
from app.database.models.produto import ProdutoModel
from app.database.models.usuario import UsuarioModel
from app.database.models.endereco import EnderecoModel
from app.domain.vendedores.dto.produto_vendedor_dto import AtualizarProdutoVendedorDTO
from app.domain.vendedores.horario_funcionamento import HorarioFuncionamento
from app.domain.vendedores.interfaces.vendedor_repository import VendedorRepository
from app.domain.vendedores.produto_vendedor import ProdutoVendedor, ProdutoVendedorComProdutoInfo, StatusProduto
from app.domain.vendedores.read_models import HorarioFuncionamentoReadInfo, VendedorReadInfo
from app.domain.vendedores.vendedor import Vendedor
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from decimal import Decimal

class VendedorRepositoryImpl(VendedorRepository):

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def save(self, vendedor: Vendedor) -> None:
        vendedor_model = VendedorModel(**vendedor.model_dump())
        self.session.add(vendedor_model)
        await self.session.commit()
    
    async def find_read_by_id_ativo(self, vendedor_id: str) -> VendedorReadInfo | None:
        result = await self.session.execute(
            select(VendedorModel, EnderecoModel.latitude, EnderecoModel.longitude)
            .join(UsuarioModel, UsuarioModel.id == VendedorModel.usuario_id)
            .outerjoin(EnderecoModel, EnderecoModel.vendedor_id == VendedorModel.id)
            .where(VendedorModel.id == vendedor_id)
            .where(UsuarioModel.ativo == True)
        )
        row = result.first()
        if not row:
            return None
        vendedor_model, latitude, longitude = row

        return VendedorReadInfo(
            id=vendedor_model.id,
            usuario_id=vendedor_model.usuario_id,
            comunidade_id=vendedor_model.comunidade_id,
            nome_fantasia=vendedor_model.nome_fantasia,
            nome_fantasia_slug=vendedor_model.nome_fantasia_slug,
                chave_pix=vendedor_model.chave_pix,
            descricao=vendedor_model.descricao,
            imagem_url=vendedor_model.imagem_url,
            latitude=latitude,
            longitude=longitude,
            horarios_funcionamento=await self.list_horarios_vendedor(vendedor_model.id),
        )

    async def find_read_by_usuario_id(self, usuario_id: str) -> VendedorReadInfo | None:
        result = await self.session.execute(
            select(VendedorModel, EnderecoModel.latitude, EnderecoModel.longitude)
            .outerjoin(EnderecoModel, EnderecoModel.vendedor_id == VendedorModel.id)
            .where(VendedorModel.usuario_id == usuario_id)
        )
        row = result.first()
        if not row:
            return None
        vendedor_model, latitude, longitude = row

        return VendedorReadInfo(
            id=vendedor_model.id,
            usuario_id=vendedor_model.usuario_id,
            comunidade_id=vendedor_model.comunidade_id,
            nome_fantasia=vendedor_model.nome_fantasia,
            nome_fantasia_slug=vendedor_model.nome_fantasia_slug,
                chave_pix=vendedor_model.chave_pix,
            descricao=vendedor_model.descricao,
            imagem_url=vendedor_model.imagem_url,
            latitude=latitude,
            longitude=longitude,
            horarios_funcionamento=await self.list_horarios_vendedor(vendedor_model.id),
        )

    async def get_vendedores_ativos_por_comunidade(self, comunidade_id: str) -> list[VendedorReadInfo]:
        vendedor_tem_horario = exists(
            select(HorarioFuncionamentoModel.id).where(HorarioFuncionamentoModel.vendedor_id == VendedorModel.id)
        )
        result = await self.session.execute(
            select(VendedorModel, EnderecoModel.latitude, EnderecoModel.longitude)
            .join(UsuarioModel, UsuarioModel.id == VendedorModel.usuario_id)
            .outerjoin(EnderecoModel, EnderecoModel.vendedor_id == VendedorModel.id)
            .where(VendedorModel.comunidade_id == comunidade_id)
            .where(UsuarioModel.ativo.is_(True))
            .where(vendedor_tem_horario)
        )
        return [
            VendedorReadInfo(
                id=vendedor_model.id,
                usuario_id=vendedor_model.usuario_id,
                comunidade_id=vendedor_model.comunidade_id,
                nome_fantasia=vendedor_model.nome_fantasia,
                nome_fantasia_slug=vendedor_model.nome_fantasia_slug,
                chave_pix=vendedor_model.chave_pix,
                descricao=vendedor_model.descricao,
                imagem_url=vendedor_model.imagem_url,
                latitude=latitude,
                longitude=longitude,
                horarios_funcionamento=await self.list_horarios_vendedor(vendedor_model.id),
            )
            for vendedor_model, latitude, longitude in result.all()
        ]

    async def get_todos_vendedores_ativos(self) -> list[VendedorReadInfo]:
        result = await self.session.execute(
            select(VendedorModel, EnderecoModel.latitude, EnderecoModel.longitude)
            .join(UsuarioModel, UsuarioModel.id == VendedorModel.usuario_id)
            .outerjoin(EnderecoModel, EnderecoModel.vendedor_id == VendedorModel.id)
            .where(UsuarioModel.ativo.is_(True))
        )
        return [
            VendedorReadInfo(
                id=vendedor_model.id,
                usuario_id=vendedor_model.usuario_id,
                comunidade_id=vendedor_model.comunidade_id,
                nome_fantasia=vendedor_model.nome_fantasia,
                nome_fantasia_slug=vendedor_model.nome_fantasia_slug,
                chave_pix=vendedor_model.chave_pix,
                descricao=vendedor_model.descricao,
                imagem_url=vendedor_model.imagem_url,
                latitude=latitude,
                longitude=longitude,
                horarios_funcionamento=await self.list_horarios_vendedor(vendedor_model.id),
            )
            for vendedor_model, latitude, longitude in result.all()
        ]

    async def get_todos_produtos_vendedores(self) -> list[ProdutoVendedorComProdutoInfo]:
        result = await self.session.execute(
            select(
                ProdutoVendedorModel.id,
                ProdutoVendedorModel.vendedor_id,
                VendedorModel.nome_fantasia.label("vendedor_nome"),
                ProdutoVendedorModel.produto_id,
                ProdutoModel.nome,
                ProdutoModel.descricao,
                ProdutoModel.categoria_id,
                case(
                    (ProdutoVendedorModel.imagem_url.is_not(None), ProdutoVendedorModel.imagem_url),
                    else_=ProdutoModel.imagem_url
                ).label("imagem_url"),
                ProdutoModel.tipo_unidade,
                ProdutoVendedorModel.preco,
                ProdutoVendedorModel.estoque,
                ProdutoVendedorModel.status,
            )
            .join(VendedorModel, VendedorModel.id == ProdutoVendedorModel.vendedor_id)
            .join(UsuarioModel, UsuarioModel.id == VendedorModel.usuario_id)
            .join(ProdutoModel, ProdutoModel.id == ProdutoVendedorModel.produto_id)
            .where(UsuarioModel.ativo.is_(True))
            .where(ProdutoVendedorModel.ativo.is_(True))
            .order_by(ProdutoVendedorModel.id.desc())
        )

        return [
            ProdutoVendedorComProdutoInfo(
                produto_vendedor_id=row.id,
                vendedor_id=row.vendedor_id,
                vendedor_nome=row.vendedor_nome,
                produto_id=row.produto_id,
                produto_nome=row.nome,
                produto_descricao=row.descricao,
                categoria_id=row.categoria_id,
                imagem_url=row.imagem_url or "https://images.unsplash.com/photo-1542838132-92c53300491e?w=500",
                tipo_unidade=row.tipo_unidade if isinstance(row.tipo_unidade, str) else row.tipo_unidade.value,
                preco=row.preco,
                estoque=row.estoque,
                status=row.status if isinstance(row.status, str) else row.status.value,
            )
            for row in result.all()
        ]

    async def get_produtos_vendedor_ordenado(self, vendedor_id: str) -> list[ProdutoVendedorComProdutoInfo]:
        result = await self.session.execute(
            select(
                ProdutoVendedorModel.id,
                ProdutoVendedorModel.vendedor_id,
                VendedorModel.nome_fantasia.label("vendedor_nome"), # Adicionado
                ProdutoVendedorModel.produto_id,
                ProdutoModel.nome,
                ProdutoModel.descricao,
                case(
                    (ProdutoVendedorModel.imagem_url.is_not(None), ProdutoVendedorModel.imagem_url),
                    else_=ProdutoModel.imagem_url
                ).label("imagem_url"),
                ProdutoModel.tipo_unidade,
                ProdutoVendedorModel.preco,
                ProdutoVendedorModel.estoque,
                ProdutoVendedorModel.status,
            )
            .join(ProdutoModel, ProdutoModel.id == ProdutoVendedorModel.produto_id)
            .join(VendedorModel, VendedorModel.id == ProdutoVendedorModel.vendedor_id) # Adicionado join
            .where(ProdutoVendedorModel.vendedor_id == vendedor_id)
            .where(ProdutoVendedorModel.ativo.is_(True))
            .order_by(
                case(
                    (ProdutoVendedorModel.status == StatusProduto.DISPONIVEL, 0),
                    (ProdutoVendedorModel.status == StatusProduto.ESGOTADO, 1),
                    else_=2,
                ),
            )
        )

        return [
            ProdutoVendedorComProdutoInfo(
                produto_vendedor_id=row.id,
                vendedor_id=row.vendedor_id,
                vendedor_nome=row.vendedor_nome, # Adicionado
                produto_id=row.produto_id,
                produto_nome=row.nome,
                produto_descricao=row.descricao,
                imagem_url=row.imagem_url or "https://images.unsplash.com/photo-1542838132-92c53300491e?w=500",
                tipo_unidade=row.tipo_unidade if isinstance(row.tipo_unidade, str) else row.tipo_unidade.value,
                preco=row.preco,
                estoque=row.estoque,
                status=row.status if isinstance(row.status, str) else row.status.value,
            )
            for row in result.all()
        ]

    async def get_produtos_vendedores_por_comunidade(self, comunidade_id: str) -> list[ProdutoVendedorComProdutoInfo]:
        result = await self.session.execute(
            select(
                ProdutoVendedorModel.id,
                ProdutoVendedorModel.vendedor_id,
                VendedorModel.nome_fantasia.label("vendedor_nome"), # Adicionado
                ProdutoVendedorModel.produto_id,
                ProdutoModel.nome,
                ProdutoModel.descricao,
                ProdutoModel.categoria_id,
                case(
                    (ProdutoVendedorModel.imagem_url.is_not(None), ProdutoVendedorModel.imagem_url),
                    else_=ProdutoModel.imagem_url
                ).label("imagem_url"),
                ProdutoModel.tipo_unidade,
                ProdutoVendedorModel.preco,
                ProdutoVendedorModel.estoque,
                ProdutoVendedorModel.status,
            )
            .join(VendedorModel, VendedorModel.id == ProdutoVendedorModel.vendedor_id)
            .join(UsuarioModel, UsuarioModel.id == VendedorModel.usuario_id)
            .join(ProdutoModel, ProdutoModel.id == ProdutoVendedorModel.produto_id)
            .where(VendedorModel.comunidade_id == comunidade_id)
            .where(UsuarioModel.ativo.is_(True))
            .where(ProdutoVendedorModel.ativo.is_(True))
            .order_by(
                ProdutoModel.nome,
                case(
                    (ProdutoVendedorModel.status == StatusProduto.DISPONIVEL, 0),
                    (ProdutoVendedorModel.status == StatusProduto.ESGOTADO, 1),
                    else_=2,
                ),
            )
        )

        return [
            ProdutoVendedorComProdutoInfo(
                produto_vendedor_id=row.id,
                vendedor_id=row.vendedor_id,
                vendedor_nome=row.vendedor_nome, # Adicionado
                produto_id=row.produto_id,
                produto_nome=row.nome,
                produto_descricao=row.descricao,
                categoria_id=row.categoria_id,
                imagem_url=row.imagem_url or "https://images.unsplash.com/photo-1542838132-92c53300491e?w=500",
                tipo_unidade=row.tipo_unidade if isinstance(row.tipo_unidade, str) else row.tipo_unidade.value,
                preco=row.preco,
                estoque=row.estoque,
                status=row.status if isinstance(row.status, str) else row.status.value,
            )
            for row in result.all()
        ]

    async def add_produto_vendedor(self, produto_vendedor: ProdutoVendedor) -> None:
        model = ProdutoVendedorModel(
            id=produto_vendedor.id,
            vendedor_id=produto_vendedor.vendedor_id,
            produto_id=produto_vendedor.produto_id,
            preco=produto_vendedor.preco,
            estoque=produto_vendedor.estoque,
            imagem_url=produto_vendedor.imagem_url,
            status=produto_vendedor.status,
            ativo=True
        )
        self.session.add(model)
        await self.session.commit()

    async def update_produto_vendedor(self, produto_vendedor_id: str, vendedor_id: str, dto: AtualizarProdutoVendedorDTO) -> None:
        result = await self.session.execute(
            select(ProdutoVendedorModel).where(
                ProdutoVendedorModel.id == produto_vendedor_id,
                ProdutoVendedorModel.vendedor_id == vendedor_id
            )
        )
        model = result.scalars().first()
        if not model:
            return

        if dto.preco is not None:
            model.preco = Decimal(str(dto.preco))
        if dto.estoque is not None:
            model.estoque = dto.estoque
        if dto.imagem_url is not None:
            if model.imagem_url and model.imagem_url != dto.imagem_url:
                from app.utils.storage import deletar_imagem_storage
                deletar_imagem_storage(model.imagem_url)
            model.imagem_url = dto.imagem_url
        if dto.status is not None:
            model.status = StatusProduto(dto.status)

        await self.session.commit()

    async def delete_produto_vendedor(self, produto_vendedor_id: str, vendedor_id: str) -> None:
        result = await self.session.execute(
            select(ProdutoVendedorModel).where(
                ProdutoVendedorModel.id == produto_vendedor_id,
                ProdutoVendedorModel.vendedor_id == vendedor_id
            )
        )
        model = result.scalars().first()
        if model:
            await self.session.delete(model)
            await self.session.commit()

    async def add_horario_funcionamento(self, horario: HorarioFuncionamento) -> None:
        self.session.add(HorarioFuncionamentoModel(**horario.model_dump()))
        await self.session.commit()

    async def update_horario_funcionamento(self, horario: HorarioFuncionamento) -> None:
        horario_model = await self.session.get(HorarioFuncionamentoModel, horario.id)
        if not horario_model:
            return
        horario_model.dia_semana = horario.dia_semana
        horario_model.hora_inicio = horario.hora_inicio
        horario_model.hora_fim = horario.hora_fim
        horario_model.todo_tempo = horario.todo_tempo
        await self.session.commit()

    async def find_horario_by_id_vendedor(self, horario_id: str, vendedor_id: str) -> HorarioFuncionamento | None:
        result = await self.session.execute(
            select(HorarioFuncionamentoModel)
            .where(HorarioFuncionamentoModel.id == horario_id)
            .where(HorarioFuncionamentoModel.vendedor_id == vendedor_id)
        )
        horario_model = result.scalars().first()
        if not horario_model:
            return None
        return HorarioFuncionamento.model_validate(horario_model, from_attributes=True)

    async def list_horarios_vendedor(self, vendedor_id: str) -> list[HorarioFuncionamentoReadInfo]:
        result = await self.session.execute(
            select(HorarioFuncionamentoModel)
            .where(HorarioFuncionamentoModel.vendedor_id == vendedor_id)
            .order_by(HorarioFuncionamentoModel.dia_semana, HorarioFuncionamentoModel.hora_inicio)
        )
        horarios_model = result.scalars().all()
        return [
            HorarioFuncionamentoReadInfo.model_validate(horario_model, from_attributes=True)
            for horario_model in horarios_model
        ]

