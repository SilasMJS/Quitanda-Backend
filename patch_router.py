import os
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
