# main.py
from fastapi import FastAPI
from app.routers import produto, categorias, estoque
from app.db.database import engine
from app.db.base import Base

# Cria todas as tabelas no banco
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Incluindo com prefixo global de API
app.include_router(produto.router, prefix="/api/v1")
app.include_router(categorias.router, prefix="/api/v1")
app.include_router(estoque.router, prefix="/api/v1")
