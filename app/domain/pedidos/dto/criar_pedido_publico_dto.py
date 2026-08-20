from datetime import datetime
from typing import Annotated, TypedDict

from pydantic import Field

from app.domain.pedidos.dto.criar_pedido_dto import CriarPedidoItemDTO


class CriarPedidoPublicoDTO(TypedDict):
    nome: Annotated[str, Field(..., min_length=2, description="Nome do cliente")]
    telefone: Annotated[str, Field(..., description="Telefone do cliente")]
    forma_pagamento: Annotated[str | None, Field(default=None, description="Forma de pagamento (Pix, Cartao, Dinheiro)")]
    data_retirada: Annotated[datetime | None, Field(default=None, description="Data e hora de retirada")]
    observacao: Annotated[str | None, Field(default=None, description="Observacao ou descricao para o vendedor")]
    itens: Annotated[list[CriarPedidoItemDTO], Field(..., min_length=1, description="Itens do checkout")]
