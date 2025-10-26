from pydantic import BaseModel

class Categoria(BaseModel):
    id: int
    nome: str
    descricao: str

    def criar_categoria(self, id: int, nome: str, descricao: str) -> 'Categoria':
        return Categoria(
            id=id,
            nome=nome,
            descricao=descricao
        )
    
    def atualizar_categoria(self, nome: str = None, descricao: str = None) -> None:
        if nome is not None:
            self.nome = nome
        if descricao is not None:
            self.descricao = descricao 
    
    def deletar_categoria(self) -> None:
        # Lógica para deletar a categoria
        pass