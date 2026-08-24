from typing import Annotated
from fastapi import APIRouter, Body, Depends

from app.dependencies import get_current_user, get_endereco_service, get_vendedor_service
from app.domain.auth.decorators.authorization import require_roles
from app.domain.enderecos.dto.criar_endereco_dto import CriarEnderecoDTO
from app.domain.enderecos.endereco_service import EnderecoService
from app.domain.usuarios.usuario import ETipoUsuario, Usuario
from app.domain.vendedores.dto.horario_funcionamento_dtos import (
    AtualizarHorarioFuncionamentoDTO,
    CriarHorarioFuncionamentoDTO,
)
from app.domain.vendedores.dto.produto_vendedor_dto import AtualizarProdutoVendedorDTO, CriarProdutoVendedorDTO
from app.domain.vendedores.dto.vendedores_dto import CriarVendedorDTO, AtualizarVendedorDTO
from app.domain.vendedores.read_models import HorarioFuncionamentoReadInfo
from app.domain.vendedores.vendedor_service import VendedorService
from app.http.mappers.enderecos import map_endereco


class VendedoresRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.prefix = "/vendedores"
        self.tags = ["vendedores"]
        self.registrar_rotas()
        
    def registrar_rotas(self):
        
        @self.get("/", summary="[WEB] Listar Vendedores", description="Exibe a lista pÃºblica de quitandas para os clientes.")
        async def listar_vendedores(
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            vendedores = await vendedor_service.listar_todos_vendedores()
            return [v.model_dump(mode="json") for v in vendedores]
        
        @self.post("/", summary="[APP] Criar Perfil de Vendedor", description="Cria um novo vendedor associado a um usuÃ¡rio existente. Se for CLIENTE, sÃ³ pode criar para si mesmo.")
        @require_roles([ETipoUsuario.ADMIN, ETipoUsuario.CLIENTE])
        async def criar_vendedor(
            body: Annotated[CriarVendedorDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            from fastapi import HTTPException
            if current_user.tipo != ETipoUsuario.ADMIN and body["usuario_id"] != current_user.id:
                raise HTTPException(status_code=403, detail="Acesso negado: VocÃª sÃ³ pode criar um perfil de vendedor para si mesmo.")
                
            vendedor = await vendedor_service.criar_vendedor(body)
            return vendedor.model_dump(mode="json")

        @self.put("/me", summary="[APP] Atualizar Perfil de Vendedor", description="Atualiza os dados da quitanda do vendedor autenticado.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def atualizar_vendedor(
            body: Annotated[AtualizarVendedorDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            from fastapi import HTTPException
            vendedor_atual = await vendedor_service.get_meus_produtos_vendedor(current_user.id)
            if not vendedor_atual:
                raise HTTPException(status_code=404, detail="Perfil de vendedor não encontrado.")
                
            vendedor = await vendedor_service.atualizar_vendedor(vendedor_atual.id, body)
            return vendedor.model_dump(mode="json")

        @self.put("/{vendedor_id}", summary="[ADMIN] Atualizar Vendedor", description="Atualiza os dados de qualquer vendedor pelo ID.")
        @require_roles([ETipoUsuario.ADMIN])
        async def atualizar_vendedor_por_id(
            vendedor_id: str,
            body: Annotated[AtualizarVendedorDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            vendedor = await vendedor_service.atualizar_vendedor(vendedor_id, body)
            return vendedor.model_dump(mode="json")

        @self.get("/{vendedor_id}/endereco", description="Endereco do ponto de venda do vendedor")
        async def obter_endereco_vendedor(
            vendedor_id: str,
            endereco_service: Annotated[EnderecoService, Depends(get_endereco_service)],
        ):
            endereco = await endereco_service.get_por_vendedor(vendedor_id)
            return map_endereco(endereco).model_dump(mode="json")

        @self.put("/me/endereco", summary="[APP] Atualizar Endereco da Minha Quitanda", description="Cria ou atualiza o endereco do ponto de venda do vendedor autenticado.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def atualizar_endereco_meu_vendedor(
            body: Annotated[CriarEnderecoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
            endereco_service: Annotated[EnderecoService, Depends(get_endereco_service)],
        ):
            from fastapi import HTTPException
            vendedor_atual = await vendedor_service.get_meus_produtos_vendedor(current_user.id)
            if not vendedor_atual:
                raise HTTPException(status_code=404, detail="Perfil de vendedor não encontrado.")

            endereco = await endereco_service.criar_ou_atualizar_para_vendedor(vendedor_atual.id, body)
            return map_endereco(endereco).model_dump(mode="json")

        @self.put("/{vendedor_id}/endereco", summary="[ADMIN] Atualizar Endereco do Vendedor", description="Cria ou atualiza o endereco do ponto de venda de qualquer vendedor pelo ID.")
        @require_roles([ETipoUsuario.ADMIN])
        async def atualizar_endereco_vendedor_por_id(
            vendedor_id: str,
            body: Annotated[CriarEnderecoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            endereco_service: Annotated[EnderecoService, Depends(get_endereco_service)],
        ):
            endereco = await endereco_service.criar_ou_atualizar_para_vendedor(vendedor_id, body)
            return map_endereco(endereco).model_dump(mode="json")

        @self.get("/me/produtos", summary="[APP] Meus Produtos", description="Lista os produtos vinculados Ã  quitanda do vendedor autenticado.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def listar_meus_produtos_vendedor(
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
        ):
            vendedor = await vendedor_service.get_meus_produtos_vendedor(current_user.id)
            return vendedor.model_dump(mode="json")

        @self.get("/{vendedor_id}/produtos", description="Lista produtos_vendedores de um vendedor")
        async def listar_produtos_vendedor_por_id(
            vendedor_id: str,
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
        ):
            vendedor = await vendedor_service.get_produtos_vendedor_por_id(vendedor_id)
            return vendedor.model_dump(mode="json")

        @self.post("/produtos", summary="[APP] Cadastrar Produto na Vitrine", description="Vincula um produto existente Ã  quitanda do vendedor autenticado, definindo preÃ§o e estoque.")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def cadastrar_produto_vendedor(
            body: Annotated[CriarProdutoVendedorDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            await vendedor_service.cadastrar_produto_vendedor(current_user.id, body)
            return {"message": "Produto cadastrado para vendedor"}

        @self.put("/produtos/{produto_vendedor_id}", description="Atualiza um produto do vendedor autenticado")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def atualizar_produto_vendedor(
            produto_vendedor_id: str,
            body: Annotated[AtualizarProdutoVendedorDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            await vendedor_service.atualizar_produto_vendedor(current_user.id, produto_vendedor_id, body)
            return {"message": "Produto atualizado"}

        @self.delete("/produtos/{produto_vendedor_id}", description="Remove um produto do vendedor autenticado")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def deletar_produto_vendedor(
            produto_vendedor_id: str,
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)]
        ):
            await vendedor_service.deletar_produto_vendedor(current_user.id, produto_vendedor_id)
            return {"message": "Produto removido"}

        @self.post("/me/horarios", description="Registra horario de funcionamento do vendedor autenticado")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def registrar_horario_funcionamento(
            body: Annotated[CriarHorarioFuncionamentoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
        ) -> HorarioFuncionamentoReadInfo:
            horario = await vendedor_service.registrar_horario_funcionamento(current_user.id, body)
            return horario

        @self.put("/me/horarios/{horario_id}", description="Atualiza um horario de funcionamento do vendedor autenticado")
        @require_roles([ETipoUsuario.VENDEDOR])
        async def atualizar_horario_funcionamento(
            horario_id: str,
            body: Annotated[AtualizarHorarioFuncionamentoDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            vendedor_service: Annotated[VendedorService, Depends(get_vendedor_service)],
        ):
            horario = await vendedor_service.atualizar_horario_funcionamento(current_user.id, horario_id, body)
            return horario.model_dump(mode="json")

