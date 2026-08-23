import os

def deletar_imagem_storage(imagem_url: str | None) -> None:
    if not imagem_url:
        return
        
    # A URL salva no banco geralmente é http://127.0.0.1:8000/storage/comunidades/xxx.jpg
    # Precisamos extrair apenas "storage/comunidades/xxx.jpg"
    try:
        if "/storage/" in imagem_url:
            path_relativo = imagem_url.split("/storage/")[1]
            caminho_fisico = os.path.join("storage", path_relativo)
            
            if os.path.exists(caminho_fisico):
                os.remove(caminho_fisico)
    except Exception as e:
        print(f"Erro ao tentar deletar imagem antiga: {e}")
