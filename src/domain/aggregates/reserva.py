# src/domain/aggregates/reserva.py
# -*- coding: utf-8 -*-
from enum import Enum
from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal
from typing import List

class StatusReserva(str, Enum):
    PENDENTE = "pendente"
    CONFIRMADO = "confirmado"
    CANCELADO = "cancelado"

class TipoPagamento(str, Enum):
    PIX = "pix"
    DINHEIRO = "dinheiro"

class StatusPagamento(str, Enum):
    PENDENTE = "pendente"
    PAGO = "pago"
    ESTORNADO = "estornado"

class ReservaItem(BaseModel):
    id: int
    produto_id: int
    quantidade: int
    preco_unitario: Decimal
    preco_total: Decimal

class Pagamento(BaseModel):
    id: int
    data_hora: datetime = Field(default_factory=datetime.now)
    valor: Decimal
    tipo: TipoPagamento
    status: StatusPagamento = StatusPagamento.PENDENTE

class Reserva(BaseModel):
    id: int
    usuario_id: int
    vendedor_id: int
    data_hora: datetime = Field(default_factory=datetime.now)
    status: StatusReserva = StatusReserva.PENDENTE
    itens: List[ReservaItem] = []
    pagamentos: List[Pagamento] = []

    @property
    def valor_total(self) -> Decimal:
        return sum(item.preco_total for item in self.itens)

    def adicionar_item(self, produto_id: int, quantidade: int, preco_unitario: Decimal):
        if self.status != StatusReserva.PENDENTE:
            raise ValueError("Não é possível adicionar produtos a uma reserva que não esteja pendente.")
        
        # Lógica para verificar se o item já existe e atualizar a quantidade, ou adicionar um novo.
        # Por simplicidade, vamos apenas adicionar um novo item.
        novo_item = ReservaItem(
            id=len(self.itens) + 1, # Apenas para exemplo, o ID deveria ser gerado de outra forma
            produto_id=produto_id,
            quantidade=quantidade,
            preco_unitario=preco_unitario,
            preco_total=preco_unitario * quantidade
        )
        self.itens.append(novo_item)

    def adicionar_pagamento(self, valor: Decimal, tipo: TipoPagamento):
        if self.status not in [StatusReserva.PENDENTE, StatusReserva.CONFIRMADO]:
            raise ValueError("Não é possível adicionar pagamentos a uma reserva com este status.")
            
        novo_pagamento = Pagamento(
            id=len(self.pagamentos) + 1, # Apenas para exemplo
            valor=valor,
            tipo=tipo
        )
        self.pagamentos.append(novo_pagamento)

    def confirmar(self):
        if self.status != StatusReserva.PENDENTE:
            raise ValueError("Apenas reservas pendentes podem ser confirmadas.")
        if not self.itens:
            raise ValueError("Não é possível confirmar uma reserva vazia.")
        self.status = StatusReserva.CONFIRMADO

    def cancelar(self):
        if self.status not in [StatusReserva.PENDENTE, StatusReserva.CONFIRMADO]:
            raise ValueError("Apenas reservas pendentes ou confirmadas podem ser canceladas.")
        self.status = StatusReserva.CANCELADO
