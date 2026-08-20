from datetime import datetime
from typing import Annotated, TypedDict, NotRequired

from pydantic import Field


class CriarPedidoItemDTO(TypedDict):
    produto_vendedor_id: Annotated[str, Field(..., description="ID do produto_vendedor")]
    quantidade: Annotated[int, Field(..., gt=0, description="Quantidade solicitada")]


class CriarPedidosDTO(TypedDict):
    itens: Annotated[list[CriarPedidoItemDTO], Field(..., min_length=1, description="Itens do checkout")]
    forma_pagamento: NotRequired[str | None]
    data_retirada: NotRequired[datetime | None]
    observacao: NotRequired[str | None]
