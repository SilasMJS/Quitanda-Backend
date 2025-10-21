from pydantic import BaseModel

class ReservaItemBase(BaseModel):
    reserva_id: int
    produto_id: int
    quantidade: int
    preco_unitario: float
    preco_total: float

class ReservaItemCreate(ReservaItemBase):
    pass

class ReservaItemResponse(ReservaItemBase):
    id: int

    class Config:
        orm_mode = True