
from sqlalchemy.orm import declarative_base

Base = declarative_base()

from .usuario import UsuarioModel
from .comunidade import VendedorModel, HorarioFuncionamentoModel, ComunidadeModel, ProdutoVendedorModel
from .produto import ProdutoModel
from .endereco import EnderecoModel
from .pedido import PedidoModel, PedidoItemModel
from .postagem import PostagemModel
from .categorias import CategoriaProdutoModel, TipoComunidadeModel
from .suporte import TicketSuporteModel
from .atividade import AtividadeModel
