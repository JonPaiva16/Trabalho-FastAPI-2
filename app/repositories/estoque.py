from sqlalchemy.orm import Session
from app.models import estoque as estoque_model
from app.models import produto as produto_model
from app.schemas import estoque as estoque_schema
from fastapi import HTTPException
from app.models.estoque import TipoMovimento

def calcular_saldo(db: Session, produto_id: int):
    entradas = db.query(estoque_model.EstoqueMovimento).filter(
        estoque_model.EstoqueMovimento.produto_id == produto_id,
        estoque_model.EstoqueMovimento.tipo == TipoMovimento.ENTRADA
    ).all()
    saidas = db.query(estoque_model.EstoqueMovimento).filter(
        estoque_model.EstoqueMovimento.produto_id == produto_id,
        estoque_model.EstoqueMovimento.tipo == TipoMovimento.SAIDA
    ).all()
    total_entradas = sum(e.quantidade for e in entradas)
    total_saidas = sum(s.quantidade for s in saidas)
    return total_entradas - total_saidas

def criar_movimento(db: Session, movimento: estoque_schema.EstoqueMovimentoCreate):
    prod = db.query(produto_model.Produto).filter(produto_model.Produto.id == movimento.produto_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    if movimento.quantidade <= 0:
        raise HTTPException(status_code=400, detail="Quantidade deve ser maior que zero")
    if movimento.tipo == TipoMovimento.SAIDA:
        saldo = calcular_saldo(db, movimento.produto_id)
        from app.core.config import ALLOW_NEGATIVE_STOCK
        if not ALLOW_NEGATIVE_STOCK and saldo - movimento.quantidade < 0:
            raise HTTPException(status_code=400, detail="Saldo insuficiente para esta saída")
    db_mov = estoque_model.EstoqueMovimento(
        produto_id=movimento.produto_id,
        tipo=movimento.tipo,
        quantidade=movimento.quantidade,
        motivo=movimento.motivo
    )
    db.add(db_mov)
    db.commit()
    db.refresh(db_mov)
    return db_mov

def produtos_abaixo_minimo(db: Session):
    prods = db.query(produto_model.Produto).filter(produto_model.Produto.ativo == True).all()
    resultado = []
    for p in prods:
        saldo = calcular_saldo(db, p.id)
        if saldo < (p.estoque_minimo or 0):
            resultado.append({"produto_id": p.id, "nome": p.nome, "saldo": saldo, "estoque_minimo": p.estoque_minimo})
    return resultado

def resumo_estoque(db: Session):
    prods = db.query(produto_model.Produto).all()
    lista = []
    for p in prods:
        saldo = calcular_saldo(db, p.id)
        lista.append({
            "produto_id": p.id,
            "nome": p.nome,
            "saldo": saldo,
            "estoque_minimo": p.estoque_minimo,
            "abaixo_minimo": saldo < (p.estoque_minimo or 0)
        })
    return lista

def listar_extrato(db: Session, produto_id: int, limit: int = 50, offset: int = 0):
    query = db.query(estoque_model.EstoqueMovimento).filter(estoque_model.EstoqueMovimento.produto_id == produto_id)
    return query.order_by(estoque_model.EstoqueMovimento.criado_em.desc()).offset(offset).limit(limit).all()
