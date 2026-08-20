import os
import re

# 1. DTO
os.makedirs('app/domain/usuarios/dto', exist_ok=True)
with open('app/domain/usuarios/dto/atualizar_usuario_dto.py', 'w') as f:
    f.write("""from pydantic import BaseModel
from typing import Optional

class AtualizarUsuarioDTO(BaseModel):
    nome: Optional[str] = None
    imagem_url: Optional[str] = None
""")

# 2. Service Update Method
with open('app/domain/usuarios/services/usuario_service.py', 'r', encoding='utf-8') as f:
    content = f.read()

if "async def atualizar_usuario(" not in content:
    content = content.replace("from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO",
"from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO\nfrom app.domain.usuarios.dto.atualizar_usuario_dto import AtualizarUsuarioDTO")
    
    content += """
    async def atualizar_usuario(self, usuario_id: str, dto: AtualizarUsuarioDTO) -> Usuario:
        usuario_model = await self.usuario_repository.session.get(UsuarioModel, usuario_id)
        if not usuario_model:
            from app.domain.error import DomainError
            raise DomainError(message="Usuário não encontrado", code=404)
        
        update_data = dto.model_dump(exclude_unset=True)
        for k, v in update_data.items():
            setattr(usuario_model, k, v)
        await self.usuario_repository.session.commit()
        return await self.get_usuario_por_id(usuario_id)
"""
    # Quick hack: we use session directly for the update.
    # We need to import UsuarioModel in the service
    content = content.replace("from app.domain.usuarios.usuario import Usuario",
"from app.domain.usuarios.usuario import Usuario\nfrom app.database.models.usuario import UsuarioModel")
    with open('app/domain/usuarios/services/usuario_service.py', 'w', encoding='utf-8') as f:
        f.write(content)


# 3. Mappers (to expose imagem_url)
with open('app/http/mappers/usuarios.py', 'r', encoding='utf-8') as f:
    content = f.read()
    if "imagem_url" not in content:
        content = content.replace("tipo=usuario.tipo.value", "tipo=usuario.tipo.value,\n        imagem_url=usuario.imagem_url")
        with open('app/http/mappers/usuarios.py', 'w', encoding='utf-8') as f:
            f.write(content)

with open('app/domain/usuarios/dto/usuario_publico.py', 'r', encoding='utf-8') as f:
    content = f.read()
    if "imagem_url" not in content:
        content = content.replace("tipo: str", "tipo: str\n    imagem_url: str | None = None")
        with open('app/domain/usuarios/dto/usuario_publico.py', 'w', encoding='utf-8') as f:
            f.write(content)

# 4. Router Update
with open('app/routers/usuarios.py', 'r', encoding='utf-8') as f:
    content = f.read()
if "def atualizar_usuario_atual(" not in content:
    content = content.replace("from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO",
"from app.domain.usuarios.dto.criar_usuario import CriarUsuarioDTO\nfrom app.domain.usuarios.dto.atualizar_usuario_dto import AtualizarUsuarioDTO")
    
    route = """
        @self.put("/me", summary="[APP] Atualizar Meu Perfil", description="Atualiza os dados gerais do usuário logado.")
        async def atualizar_usuario_atual(
            body: Annotated[AtualizarUsuarioDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            usuario_service: Annotated[UsuarioService, Depends(get_usuario_service)],
        ):
            usuario = await usuario_service.atualizar_usuario(current_user.id, body)
            return map_usuario_publico(usuario).model_dump(mode="json")
            
        @self.put("/{usuario_id}")
        @require_roles([ETipoUsuario.ADMIN])
        async def atualizar_usuario_por_id(
            usuario_id: str,
            body: Annotated[AtualizarUsuarioDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            usuario_service: Annotated[UsuarioService, Depends(get_usuario_service)],
        ):
            usuario = await usuario_service.atualizar_usuario(usuario_id, body)
            return map_usuario_publico(usuario).model_dump(mode="json")
"""
    content = content.replace("def registrar_rotas(self):", f"def registrar_rotas(self):\n{route}")
    with open('app/routers/usuarios.py', 'w', encoding='utf-8') as f:
        f.write(content)

print("Usuario Update backend DONE")
