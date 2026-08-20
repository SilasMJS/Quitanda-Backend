

from typing import Annotated
from fastapi import APIRouter, Body, Cookie, Depends, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm, HTTPBearer, HTTPAuthorizationCredentials

from app.dependencies import get_auth_service
from app.domain.auth.auth_errors import TokenNotFoundError
from app.domain.auth.auth_service import AuthService
from app.domain.auth.dto.completar_cadastro_simplificado_dto import CompletarCadastroSimplificadoDTO
from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO
from app.http.cookies import Cookies
from app.http.mappers.usuarios import map_usuario_publico
from app.http.schemas.auth import CompletarCadastroResponse, TokenAuthResponse
from fastapi import HTTPException
from app.domain.usuarios.usuario import ETipoUsuario
from app.dependencies import get_usuario_repository
from app.domain.usuarios.interfaces.usurario_repository import UsuarioRepository
from app.settings import get_settings


class AuthRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prefix="/auth", tags=["auth"], **kwargs)
        
        self.registrar_rotas()
    
    def registrar_rotas(self):
        
        @self.post("/signup", summary="[APP] Criar Conta", description="Cria uma nova conta (Cliente). Retorna o token JWT.")
        async def signup(
            response: Response,
            body: Annotated[CriarUsuarioDTO, Body()],
            auth_service: Annotated[AuthService, Depends(get_auth_service)]
        ):
            
            result = await auth_service.signup(body)
            response.set_cookie(key="refresh_token", value=result.refresh_token, httponly=True, secure=True)
            
            return TokenAuthResponse(access_token=result.access_token, token_type=result.token_type)
        
        @self.post("/signin", summary="[APP/WEB] Login / Autenticação", description="Recebe telefone (no campo username) e senha. Retorna os tokens JWT.")
        async def login(
            response: Response,
            form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
            auth_service: Annotated[AuthService, Depends(get_auth_service)],
        ):
            
            result = await auth_service.login(form_data.username, form_data.password)
            
            response.set_cookie(key="refresh_token", value=result.refresh_token, httponly=True, secure=True)
            
            return TokenAuthResponse(access_token=result.access_token, token_type=result.token_type)
        
        @self.post("/refresh", summary="Atualizar Token JWT", description="Usa o refresh token (em cookies) para gerar um novo access token.")
        async def refresh_token(
            cookies: Annotated[Cookies, Cookie()],
            auth_service: Annotated[AuthService, Depends(get_auth_service)],
        ):
            if not cookies.refresh_token:
                raise TokenNotFoundError()
            
            res = await auth_service.refresh_access_token(cookies.refresh_token)
            
            cookies.refresh_token = res.refresh_token
            
            return TokenAuthResponse(access_token=res.access_token, token_type=res.token_type)

        @self.post("/completar-cadastro", summary="[APP] Completar Cadastro", description="Converte um usuário temporário/anônimo em uma conta definitiva com senha.")
        async def completar_cadastro(
            body: Annotated[CompletarCadastroSimplificadoDTO, Body()],
            auth_service: Annotated[AuthService, Depends(get_auth_service)],
        ):
            usuario = await auth_service.completar_cadastro_simplificado(body)

            return CompletarCadastroResponse(
                message="Cadastro completo com sucesso",
                usuario=map_usuario_publico(usuario)
            )
        
        @self.delete("/logout", summary="[APP/WEB] Logout", description="Invalida os tokens de autenticação atuais.")
        async def logout(
            response: Response,
            cookies: Annotated[Cookies, Cookie()],
            credentials: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())],
            auth_service: Annotated[AuthService, Depends(get_auth_service)]
        ):
            refresh_token = cookies.refresh_token
            if not refresh_token:
                raise TokenNotFoundError()

            await auth_service.logout(refresh_token=refresh_token, access_token=credentials.credentials)
            response.delete_cookie(key="refresh_token")

            return {"message": "Logout bem-sucedido"}

        @self.patch("/bootstrap-admin", summary="[DEV] Promover a Admin", description="Promove um usuário a administrador sem precisar de login usando uma chave mestra (Secret Key).")
        async def bootstrap_admin(
            telefone: str = Body(..., embed=True, description="Telefone do usuário a ser promovido"),
            master_key: str = Body(..., embed=True, description="A chave admin_secret_key configurada no .env"),
            usuario_repository: UsuarioRepository = Depends(get_usuario_repository)
        ):
            settings = get_settings()
            
            if master_key != settings.admin_secret_key:
                raise HTTPException(status_code=403, detail="Master key inválida")
                
            usuario = await usuario_repository.find_by("telefone", telefone)
            if not usuario:
                raise HTTPException(status_code=404, detail="Usuário não encontrado")
                
            usuario.tipo = ETipoUsuario.ADMIN
            await usuario_repository.update(usuario)
            
            return {"message": f"Usuário {usuario.nome} promovido a ADMINISTRADOR com sucesso."}