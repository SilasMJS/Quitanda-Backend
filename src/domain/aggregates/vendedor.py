from pydantic import BaseModel
from typing import List
from datetime import datetime
from src.domain.entities.produto import Produto
from src.domain.entities.horario_funcionamento import HorarioFuncionamento

class Vendedor(BaseModel):
    usuario_id: int
    comunidade_id: int
    nome_fantasia: str
    whatsapp: str
    descricao: str
    chave_pix: str
    produtos: List[Produto] = []
    horarios_funcionamento: List[HorarioFuncionamento] = []

    @classmethod
    def criar_vendedor(cls, usuario_id: int, comunidade_id: int, nome_fantasia: str, whatsapp: str, descricao: str, chave_pix: str) -> 'Vendedor':
        return cls(
            usuario_id=usuario_id,
            comunidade_id=comunidade_id,
            nome_fantasia=nome_fantasia,
            whatsapp=whatsapp,
            descricao=descricao,
                chave_pix=chave_pix
            )
    
    def criarProduto(self, produto: Produto):
        for p in self.produtos:
            if p.nome == produto.nome:
                raise ValueError(f"Produto com o nome '{produto.nome}' já existe.")
        self.produtos.append(produto)


    def definirHorario(self, horario: HorarioFuncionamento):
        self.horarios_funcionamento.append(horario)

    def estaAberto(self, agora: datetime) -> bool:
        for horario in self.horarios_funcionamento:
            if horario.emFuncionamento(agora):
                return True
        return False


    def delete_vendedor(self) -> None:
        pass