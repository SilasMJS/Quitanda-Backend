import bcrypt
from fastapi.exceptions import RequestValidationError
from uuid6 import uuid7
from app.database.models.usuario import UsuarioModel
from app.domain.error import DomainError

from app.domain.usuarios.interfaces.usurario_repository import UsuarioRepository
from app.domain.usuarios.usuario import ETipoUsuario, Usuario
from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO
from app.domain.usuarios.dto.atualizar_usuario_dto import AtualizarUsuarioDTO
from app.domain.usuarios.usuario_errors import UsuarioNotFoundError
from app.domain.usuarios.usuario_errors import UsuarioTipoInvalidoError

class UsuarioService:
    def __init__(self, usuario_repository: UsuarioRepository) -> None:
        self.usuario_repository = usuario_repository


    async def get_usuario_por_id(self, usuario_id: str) -> Usuario:

        usuario = await self.usuario_repository.find_by_id(usuario_id)
        if not usuario:
            raise UsuarioNotFoundError()

        return usuario
    
    async def listar_usuarios(self) -> list[Usuario]:
        return await self.usuario_repository.find_all()
    
    async def mudar_tipo_usuario(self, usuario_id: str, novo_tipo: ETipoUsuario) -> Usuario:
        usuario = await self.get_usuario_por_id(usuario_id)
        tipo_atual = usuario.tipo
        
        # Check if user has a store (VendedorModel)
        from app.database.models.comunidade import VendedorModel
        from sqlalchemy import select
        result = await self.usuario_repository.session.execute(
            select(VendedorModel).where(VendedorModel.usuario_id == usuario_id)
        )
        tem_quitanda = result.scalar_one_or_none() is not None

        if tipo_atual == ETipoUsuario.VENDEDOR and novo_tipo == ETipoUsuario.CLIENTE:
            raise UsuarioTipoInvalidoError("Um VENDEDOR não pode voltar a ser CLIENTE, pois possui dados de quitanda.")
            
        if tipo_atual == ETipoUsuario.ADMIN and novo_tipo == ETipoUsuario.CLIENTE:
            if tem_quitanda:
                raise UsuarioTipoInvalidoError("Este ADMIN possui uma quitanda registrada. Ele não pode voltar a ser CLIENTE.")
                
        if novo_tipo == ETipoUsuario.VENDEDOR and not tem_quitanda:
            raise UsuarioTipoInvalidoError("Para promover a VENDEDOR, é necessário preencher os dados da quitanda usando o formulário.")

        usuario.tipo = novo_tipo

        await self.usuario_repository.update(usuario)
        
        return usuario


    async def criar_usuario(self, dto: CriarUsuarioDTO) -> Usuario:
        nome = self._normalizar_nome(dto["nome"])
        telefone = self._normalizar_telefone(dto["telefone"])
        email = dto.get("email")
        if email == "":
            email = None
            
        existing_user = await self.usuario_repository.usuario_existe(email, telefone)

        if existing_user.telefone_exists:
            raise RequestValidationError(errors=[{
                "loc": ["body", "telefone"],
                "msg": "Telefone já cadastrado",
                "type": "value_error",
            }])

        if existing_user.email_exists and email is not None:
            raise RequestValidationError(errors=[{
                "loc": ["body", "email"],
                "msg": "Email já cadastrado",
                "type": "value_error",
            }])

        hash_password = bcrypt.hashpw(dto["password"].encode("utf-8"), bcrypt.gensalt())
        usuario = Usuario(
            id=str(uuid7()),
            nome=nome,
            email=email,
            password_hash=hash_password.decode("utf-8"),
            telefone=telefone,
            tipo=ETipoUsuario.CLIENTE,
            ativo=True,
            cadastro_completo=True,
        )

        await self.usuario_repository.save(usuario)
        
        return usuario

    async def obter_ou_criar_cadastro_simplificado(self, nome: str, telefone: str) -> Usuario:
        nome_normalizado = self._normalizar_nome(nome)
        telefone_normalizado = self._normalizar_telefone(telefone)

        usuario = await self.usuario_repository.find_by("telefone", telefone_normalizado)
        if usuario:
            if not usuario.ativo:
                raise DomainError("Usuario inativo nao pode criar pedidos", code=400)

            if not usuario.cadastro_completo and usuario.nome != nome_normalizado:
                usuario.nome = nome_normalizado
                await self.usuario_repository.update(usuario)

            return usuario

        senha_temporaria = bcrypt.hashpw(str(uuid7()).encode("utf-8"), bcrypt.gensalt())
        novo_usuario = Usuario(
            id=str(uuid7()),
            nome=nome_normalizado,
            email=None,
            password_hash=senha_temporaria.decode("utf-8"),
            telefone=telefone_normalizado,
            tipo=ETipoUsuario.CLIENTE,
            ativo=True,
            cadastro_completo=False,
        )
        await self.usuario_repository.save(novo_usuario)
        return novo_usuario

    def _normalizar_nome(self, nome: str) -> str:
        nome_normalizado = nome.strip()
        if not nome_normalizado:
            raise RequestValidationError(errors=[{
                "loc": ["body", "nome"],
                "msg": "Nome e obrigatorio",
                "type": "value_error",
            }])
        return nome_normalizado

    def _normalizar_telefone(self, telefone: str) -> str:
        telefone_normalizado = "".join(char for char in telefone if char.isdigit())
        if not telefone_normalizado:
            raise RequestValidationError(errors=[{
                "loc": ["body", "telefone"],
                "msg": "Telefone invalido",
                "type": "value_error",
            }])
        return telefone_normalizado

    def _validar_transicao_tipo(self, tipo_atual: ETipoUsuario, novo_tipo: ETipoUsuario) -> None:
        # Permitir todas as transições para o admin conforme solicitação
        return
    async def atualizar_usuario(self, usuario_id: str, dto: AtualizarUsuarioDTO) -> Usuario:
        usuario_model = await self.usuario_repository.session.get(UsuarioModel, usuario_id)
        if not usuario_model:
            from app.domain.error import DomainError
            raise DomainError(message="Usuário não encontrado", code=404)
        
        update_data = dto.model_dump(exclude_unset=True)
        
        if "imagem_url" in update_data and update_data["imagem_url"] != usuario_model.imagem_url:
            if usuario_model.imagem_url:
                from app.utils.storage import deletar_imagem_storage
                deletar_imagem_storage(usuario_model.imagem_url)
                
        for k, v in update_data.items():
            setattr(usuario_model, k, v)
        await self.usuario_repository.session.commit()
        return await self.get_usuario_por_id(usuario_id)
