import os
import shutil
from typing import BinaryIO

from starlette.concurrency import run_in_threadpool

from app.settings import get_settings


def _r2_configurado() -> bool:
    s = get_settings()
    return bool(s.r2_endpoint_url and s.r2_access_key_id and s.r2_secret_access_key and s.r2_bucket_name)


def _r2_client():
    import boto3

    s = get_settings()
    return boto3.client(
        "s3",
        endpoint_url=s.r2_endpoint_url,
        aws_access_key_id=s.r2_access_key_id,
        aws_secret_access_key=s.r2_secret_access_key,
        region_name="auto",
    )


async def salvar_imagem(tipo: str, nome_arquivo: str, arquivo: BinaryIO, content_type: str | None) -> str:
    """Salva o arquivo enviado e retorna a URL pública para acessá-lo."""
    settings = get_settings()
    chave = f"{tipo}/{nome_arquivo}"

    if _r2_configurado():
        client = _r2_client()
        extra_args = {"ContentType": content_type} if content_type else {}
        await run_in_threadpool(
            client.upload_fileobj, arquivo, settings.r2_bucket_name, chave, extra_args
        )
        return f"{settings.r2_public_url.rstrip('/')}/{chave}"

    # Fallback: disco local (desenvolvimento). Em produção sem disco persistente
    # os arquivos não sobrevivem a um redeploy/restart do serviço.
    pasta_destino = os.path.join("storage", tipo)
    os.makedirs(pasta_destino, exist_ok=True)
    caminho_completo = os.path.join(pasta_destino, nome_arquivo)
    with open(caminho_completo, "wb") as buffer:
        shutil.copyfileobj(arquivo, buffer)
    return f"/storage/{chave}"


def deletar_imagem_storage(imagem_url: str | None) -> None:
    if not imagem_url:
        return

    settings = get_settings()
    try:
        if _r2_configurado() and settings.r2_public_url and imagem_url.startswith(settings.r2_public_url):
            chave = imagem_url[len(settings.r2_public_url):].lstrip("/")
            _r2_client().delete_object(Bucket=settings.r2_bucket_name, Key=chave)
            return

        # A URL salva no banco geralmente é http://127.0.0.1:8000/storage/comunidades/xxx.jpg
        # Precisamos extrair apenas "storage/comunidades/xxx.jpg"
        if "/storage/" in imagem_url:
            path_relativo = imagem_url.split("/storage/")[1]
            caminho_fisico = os.path.join("storage", path_relativo)

            if os.path.exists(caminho_fisico):
                os.remove(caminho_fisico)
    except Exception as e:
        print(f"Erro ao tentar deletar imagem antiga: {e}")
