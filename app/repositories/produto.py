from sqlalchemy.orm import Session
from app.models.produto import Produto

def criar_produto(db: Session, dados: dict):
    p = Produto(**dados)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

def listar_produtos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Produto).offset(skip).limit(limit).all()

def get_produto(db: Session, produto_id: int):
    return db.query(Produto).filter(Produto.id == produto_id).first()
