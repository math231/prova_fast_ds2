from fastapi import FastAPI

from app import models
from app.database import engine
from app.routers import categorias, produtos

# Cria as tabelas no SQLite (sistema_final_ds2.db) se ainda não existirem
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Final DS2")

app.include_router(categorias.router)
app.include_router(produtos.router)


@app.get("/", tags=["Raiz"])
def raiz():
    return {"status": "ok", "docs": "/docs"}
