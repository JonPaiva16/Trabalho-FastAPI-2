Projeto de Gestão de Produtos e Estoque

Este projeto é uma API construída com FastAPI, SQLAlchemy e SQLite para gerenciamento de produtos, categorias e estoque.  

---

Estrutura do Projeto

- app/main.py → arquivo principal que inicializa a aplicação.
- app/routers/ → contém as rotas de:
  - produto.py
  - categorias.py
  - estoque.py
- app/models/ → modelos do banco de dados.
- app/schemas/ → schemas Pydantic para validação de dados.
- app/db/ → configuração do banco de dados.
- app.db → arquivo SQLite criado automaticamente.

---

Como Executar

1. Crie e ative o ambiente virtual:
python -m venv venv
.\venv\Scripts\Activate.ps1

2. Instale as dependências:
pip install -r requirements.txt

3. Execute a aplicação:
uvicorn app.main:app --reload

4. Acesse a documentação interativa no Swagger:
http://127.0.0.1:8000/docs

---

Exemplos de Chamadas

Criar Categoria
POST /api/v1/categorias/
{
  "nome": "Eletronicos"
}

Criar Produto
POST /api/v1/produtos/
{
  "nome": "Iphone",
  "preco": 100.00,
  "categoria_id": 1,
  "estoque_minimo": 1,
  "ativo": true
}

Consultar Produtos
GET /api/v1/produtos/

Consultar Categorias
GET /api/v1/categorias/

Consulta de Estoque
GET /api/v1/estoque/

*(Você pode expandir com rotas de venda, devolução, extrato e resumo conforme implementação futura.)*

---

Decisão sobre Saldo Negativo

Para este projeto:

- O saldo negativo está bloqueado, ou seja, não é permitido vender produtos abaixo do estoque mínimo.
- Tentativas de venda sem estoque suficiente retornarão erro 400 com mensagem explicativa.

---

Observações

- O banco de dados SQLite (app.db) é criado automaticamente na primeira execução.
- Utilize o Swagger para testar todas as rotas com facilidade.
- Certifique-se de criar as categorias antes de adicionar produtos.
