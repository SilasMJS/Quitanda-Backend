import os
import shutil
from uuid import uuid4
from fastapi import APIRouter, UploadFile, File, HTTPException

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

            # Garantir pasta
            pasta_destino = os.path.join("storage", tipo)
            os.makedirs(pasta_destino, exist_ok=True)

            # Extrair extensão
            ext = file.filename.split('.')[-1] if '.' in file.filename else 'jpg'
            novo_nome = f"{uuid4().hex}.{ext}"
            caminho_completo = os.path.join(pasta_destino, novo_nome)

            # Salvar arquivo
            try:
                with open(caminho_completo, "wb") as buffer:
                    shutil.copyfileobj(file.file, buffer)
            except Exception as e:
                raise HTTPException(status_code=500, detail="Erro ao salvar o arquivo.")

            # Construir URL da imagem
            # Retornamos o caminho relativo para ser concatenado com a baseURL do servidor no frontend
            return {"url": f"/storage/{tipo}/{novo_nome}"}
