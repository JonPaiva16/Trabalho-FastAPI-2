from app.db.session import engine
from app.db.base import Base
import app.models.produto
import app.models.categoria
import app.models.estoque

def init():
    Base.metadata.create_all(bind=engine)
    print('Tabelas criadas')

if __name__ == '__main__':
    init()
