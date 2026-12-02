# Sistema Final DS2 – API de Categorias e Produtos

## Descrição do sistema

API REST feita para a Avaliação Final de DS2 (ETEC Itaquera). Ela cadastra **categorias** e **produtos**, guarda tudo em um banco de dados SQLite (os dados não se perdem ao reiniciar) e valida os dados de entrada.

### O Relacionamento 1:N

Uma **Categoria** pode ter **vários Produtos**, mas cada **Produto** pertence a **uma única Categoria**.
Isso é feito com a chave estrangeira `categoria_id` na tabela `produtos`, que aponta para `categorias.id`.

- Não é possível cadastrar/atualizar um produto com `categoria_id` que não existe.
- Não é possível excluir uma categoria que ainda tem produtos vinculados.

### Tecnologias

- Python 3
- FastAPI
- SQLAlchemy (ORM)
- SQLite
- Pydantic (validações)
- Uvicorn (servidor)

### Estrutura do projeto

```
app/
├── main.py          # cria o app e inclui as rotas
├── database.py      # conexão com o SQLite
├── models.py        # tabelas Categoria e Produto
├── schemas.py       # validações com Pydantic
└── routers/
    ├── categorias.py
    └── produtos.py
```

## Como rodar localmente

```bash
# 1. Clonar o repositório
git clone https://github.com/math231/sistema_final_ds2.git
cd sistema_final_ds2

# 2. Criar e ativar o ambiente virtual (Windows)
python -m venv .venv
.venv\Scripts\activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Rodar a API
python -m uvicorn app.main:app --reload
```

Abra **http://127.0.0.1:8000/docs** para usar o Swagger.
O arquivo `sistema_final_ds2.db` é criado automaticamente na primeira execução.

## Comandos Git utilizados

```bash
git init                              # inicia o repositório Git na pasta do projeto
git add .                             # adiciona todos os arquivos (respeitando o .gitignore)
git commit -m "Projeto final DS2"     # registra o commit com uma mensagem
git branch -M main                    # renomeia a branch principal para main
git remote add origin https://github.com/math231/sistema_final_ds2.git   # liga o repositório local ao do GitHub
git push -u origin main               # envia o projeto para o GitHub
```
