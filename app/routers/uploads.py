from uuid import uuid4
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.utils.storage import salvar_imagem

class UploadsRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, prefix="/upload", tags=["uploads"], **kwargs)
        self.registrar_rotas()

    def registrar_rotas(self):
        @self.post("/{tipo}", description="Faz o upload de uma imagem e retorna a URL pública")
        async def upload_imagem(tipo: str, file: UploadFile = File(...)):
            # Validar tipo permitido
            tipos_permitidos = ["comunidades", "vendedores", "produtos", "usuarios", "avatares"]
            if tipo not in tipos_permitidos:
                raise HTTPException(status_code=400, detail="Tipo de upload inválido.")

            # Validar tamanho do arquivo (limite de 20MB)
            MAX_SIZE = 20 * 1024 * 1024 # 20MB
            file.file.seek(0, 2)
            file_size = file.file.tell()
            file.file.seek(0)

            if file_size > MAX_SIZE:
                raise HTTPException(status_code=413, detail="O arquivo excede o limite de 20MB.")

            # Extrair extensão
            ext = file.filename.split('.')[-1] if '.' in file.filename else 'jpg'
            novo_nome = f"{uuid4().hex}.{ext}"

            try:
                url = await salvar_imagem(tipo, novo_nome, file.file, file.content_type)
            except Exception:
                raise HTTPException(status_code=500, detail="Erro ao salvar o arquivo.")

            return {"url": url}
