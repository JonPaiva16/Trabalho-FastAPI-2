from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas import estoque as estoque_schema
from app.repositories import estoque as estoque_repo
from app.models.estoque import TipoMovimento

router = APIRouter()

router = APIRouter(
    prefix="/estoque",
    tags=["Estoque"]
)


@router.post("/movimentos", response_model=estoque_schema.EstoqueMovimentoOut)
def criar_movimento(dados: estoque_schema.EstoqueMovimentoCreate, db: Session = Depends(get_db)):
    return estoque_repo.criar_movimento(db, dados)

@router.get("/saldo/{produto_id}", response_model=estoque_schema.SaldoOut)
def obter_saldo(produto_id: int, db: Session = Depends(get_db)):
    saldo = estoque_repo.calcular_saldo(db, produto_id)
    return {"produto_id": produto_id, "saldo": saldo}

@router.get("/produtos/abaixo-minimo")
def abaixo_minimo(db: Session = Depends(get_db)):
    return estoque_repo.produtos_abaixo_minimo(db)

@router.post("/venda")
def venda(produto_id: int, quantidade: int, db: Session = Depends(get_db)):
    mov = estoque_schema.EstoqueMovimentoCreate(produto_id=produto_id, tipo=TipoMovimento.SAIDA, quantidade=quantidade, motivo="venda")
    return estoque_repo.criar_movimento(db, mov)

@router.post("/devolucao")
def devolucao(produto_id: int, quantidade: int, db: Session = Depends(get_db)):
    mov = estoque_schema.EstoqueMovimentoCreate(produto_id=produto_id, tipo=TipoMovimento.ENTRADA, quantidade=quantidade, motivo="devolucao")
    return estoque_repo.criar_movimento(db, mov)

@router.post("/ajuste")
def ajuste(produto_id: int, tipo: TipoMovimento, quantidade: int, motivo: str, db: Session = Depends(get_db)):
    mov = estoque_schema.EstoqueMovimentoCreate(produto_id=produto_id, tipo=tipo, quantidade=quantidade, motivo=motivo)
    return estoque_repo.criar_movimento(db, mov)

@router.get("/extrato/{produto_id}")
def extrato(produto_id: int, limit: int = Query(50), offset: int = Query(0), db: Session = Depends(get_db)):
    return estoque_repo.listar_extrato(db, produto_id, limit=limit, offset=offset)

@router.get("/resumo")
def resumo(db: Session = Depends(get_db)):
    return estoque_repo.resumo_estoque(db)
