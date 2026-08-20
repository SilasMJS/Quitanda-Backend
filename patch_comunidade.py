import os

# 1. DTO
os.makedirs('app/domain/comunidades/dto', exist_ok=True)
with open('app/domain/comunidades/dto/atualizar_comunidade_dto.py', 'w') as f:
    f.write("""from pydantic import BaseModel
from typing import Optional

class AtualizarComunidadeDTO(BaseModel):
    nome: Optional[str] = None
    descricao_curta: Optional[str] = None
    descricao_longa: Optional[str] = None
    tipo: Optional[str] = None
    cor_tema: Optional[str] = None
    imagem_url: Optional[str] = None
""")

# 2. Repository Update Method
with open('app/database/repositories/comunidade.py', 'r') as f:
    content = f.read()
if "async def update(" not in content:
    content = content.replace("async def save(self, comunidade: Comunidade) -> None:", 
"""async def update(self, comunidade: Comunidade) -> None:
        model = await self.session.get(ComunidadeModel, comunidade.id)
        if model:
            for k, v in comunidade.model_dump().items():
                setattr(model, k, v)
            await self.session.commit()

    async def save(self, comunidade: Comunidade) -> None:""")
    with open('app/database/repositories/comunidade.py', 'w') as f:
        f.write(content)

with open('app/domain/comunidades/interfaces/comunidade_repository.py', 'r') as f:
    content = f.read()
if "async def update" not in content:
    content = content.replace("async def save(", "    @abstractmethod\n    async def update(self, comunidade: Comunidade) -> None: ...\n\n    @abstractmethod\n    async def save(")
    with open('app/domain/comunidades/interfaces/comunidade_repository.py', 'w') as f:
        f.write(content)

# 3. Service Update Method
with open('app/domain/comunidades/comunidade_service.py', 'r') as f:
    content = f.read()
if "async def atualizar_comunidade" not in content:
    content = content.replace("from app.domain.comunidades.dto.criar_comunidade_dto import CriarComunidadeDTO", 
"from app.domain.comunidades.dto.criar_comunidade_dto import CriarComunidadeDTO\nfrom app.domain.comunidades.dto.atualizar_comunidade_dto import AtualizarComunidadeDTO")
    content += """
    async def atualizar_comunidade(self, comunidade_id: str, dto: AtualizarComunidadeDTO) -> Comunidade:
        comunidade = await self.comunidade_repository.find_by_id(comunidade_id)
        if not comunidade:
            from app.domain.error import DomainError
            raise DomainError(message="Comunidade não encontrada", code=404)
        
        update_data = dto.model_dump(exclude_unset=True)
        comunidade_atualizada = comunidade.model_copy(update=update_data)
        await self.comunidade_repository.update(comunidade_atualizada)
        return await self.comunidade_repository.find_by_id(comunidade_id)
"""
    with open('app/domain/comunidades/comunidade_service.py', 'w') as f:
        f.write(content)

# 4. Router Update
with open('app/routers/comunidades.py', 'r', encoding='utf-8') as f:
    content = f.read()
if "def atualizar_comunidade(" not in content:
    content = content.replace("from app.domain.comunidades.dto.criar_comunidade_dto import CriarComunidadeDTO",
"from app.domain.comunidades.dto.criar_comunidade_dto import CriarComunidadeDTO\nfrom app.domain.comunidades.dto.atualizar_comunidade_dto import AtualizarComunidadeDTO")
    route = """
        @self.put("/{comunidade_id}", description="Atualiza os dados gerais da comunidade")
        @require_roles([ETipoUsuario.ADMIN])
        async def atualizar_comunidade(
            comunidade_id: str,
            body: Annotated[AtualizarComunidadeDTO, Body()],
            current_user: Annotated[Usuario, Depends(get_current_user)],
            comunidade_service: Annotated[ComunidadeService, Depends(get_comunidade_service)],
        ):
            comunidade = await comunidade_service.atualizar_comunidade(comunidade_id, body)
            return map_comunidade(comunidade).model_dump(mode="json")
"""
    content = content.replace("def registrar_rotas(self):", f"def registrar_rotas(self):\n{route}")
    with open('app/routers/comunidades.py', 'w', encoding='utf-8') as f:
        f.write(content)

print("Comunidades Update backend DONE")
