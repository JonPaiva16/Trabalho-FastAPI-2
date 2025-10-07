from pydantic import BaseModel

class CategoriaCreate(BaseModel):
    nome: str

class CategoriaOut(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True  # se estiver usando Pydantic v2
