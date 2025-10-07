from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base  # import absoluto

class Categoria(Base):
    __tablename__ = 'categorias'  # nome da tabela no plural
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    produtos = relationship('Produto', back_populates='categoria')
