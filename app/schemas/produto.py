from pydantic import BaseModel
from typing import Optional
class ProdutoCreate(BaseModel):
    nome: str
    preco: float
    categoria_id: int
    estoque_minimo: Optional[int] = 0
    ativo: Optional[bool] = True
class ProdutoOut(ProdutoCreate):
    id: int
class Config:
    from_attributes = True
