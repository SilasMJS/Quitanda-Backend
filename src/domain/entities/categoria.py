from pydantic import BaseModel

class Categoria(BaseModel):
    id: int
    nome: str
    descricao: str

    @classmethod
    def criar_categoria(cls, id: int, nome: str, descricao: str) -> 'Categoria':
        return cls(
            id=id,
            nome=nome,
            descricao=descricao
        )
    

    
    def deletar_categoria(self) -> None:
        # Lógica para deletar a categoria
        pass