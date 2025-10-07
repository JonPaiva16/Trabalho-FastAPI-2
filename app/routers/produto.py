from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas import produto as produto_schema
from app.repositories import produto as produto_repo

router = APIRouter()

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"]
)


@router.post("/", response_model=produto_schema.ProdutoOut)
def criar_produto(dados: produto_schema.ProdutoCreate, db: Session = Depends(get_db)):
    data = dados.dict()
    p = produto_repo.criar_produto(db, data)
    return p

@router.get("/", response_model=list[produto_schema.ProdutoOut])
def listar_produtos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return produto_repo.listar_produtos(db, skip, limit)
