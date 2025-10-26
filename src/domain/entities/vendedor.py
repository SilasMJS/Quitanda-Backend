from pydantic import BaseModel

class Vendedor(BaseModel):
    usuario_id: int
    comunidade_id: int
    nome_fantasia: str
    whatsapp: str
    descricao: str
    chave_pix: str


    def criar_vendedor(self, usuario_id: int, comunidade_id: int, nome_fantasia: str, whatsapp: str, descricao: str, chave_pix: str) -> 'Vendedor':
        return Vendedor(
            usuario_id=usuario_id,
            comunidade_id=comunidade_id,
            nome_fantasia=nome_fantasia,
            whatsapp=whatsapp,
            descricao=descricao,
            chave_pix=chave_pix
        )
    
    def atualizar_vendedor(self, nome_fantasia: str = None, whatsapp: str = None, descricao: str = None, chave_pix: str = None) -> 'Vendedor':
        if nome_fantasia is not None:
            self.nome_fantasia = nome_fantasia
        if whatsapp is not None:
            self.whatsapp = whatsapp
        if descricao is not None:
            self.descricao = descricao
        if chave_pix is not None:
            self.chave_pix = chave_pix
        return self
    
    def delete_vendedor(self) -> None:
        pass  # Implementar lógica de exclusão se necessário