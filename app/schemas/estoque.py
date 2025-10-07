from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

class TipoMovimento(str, Enum):
    ENTRADA = "ENTRADA"
    SAIDA = "SAIDA"

class EstoqueMovimentoCreate(BaseModel):
    produto_id: int
    tipo: TipoMovimento
    quantidade: int = Field(gt=0)
    motivo: str | None = None

class EstoqueMovimentoOut(BaseModel):
    id: int
    produto_id: int
    tipo: TipoMovimento
    quantidade: int
    motivo: str | None
    criado_em: datetime

    class Config:
        orm_mode = True

class SaldoOut(BaseModel):
    produto_id: int
    saldo: int
