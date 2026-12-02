from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/produtos", tags=["Produtos"])


def verificar_categoria(db: Session, categoria_id: int):
    # Trava de integridade: a categoria informada precisa existir
    if not db.get(models.Categoria, categoria_id):
        raise HTTPException(
            status_code=404,
            detail=f"Categoria {categoria_id} não existe",
        )


@router.post("/", response_model=schemas.ProdutoOut, status_code=status.HTTP_201_CREATED)
def criar_produto(dados: schemas.ProdutoCreate, db: Session = Depends(get_db)):
    verificar_categoria(db, dados.categoria_id)
    produto = models.Produto(**dados.model_dump())
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto


@router.get("/", response_model=List[schemas.ProdutoOut])
def listar_produtos(nome: Optional[str] = None, db: Session = Depends(get_db)):
    consulta = db.query(models.Produto)
    if nome:
        consulta = consulta.filter(models.Produto.nome.ilike(f"%{nome}%"))
    return consulta.order_by(models.Produto.nome).all()


@router.get("/{id}", response_model=schemas.ProdutoOut)
def buscar_produto(id: int, db: Session = Depends(get_db)):
    produto = db.get(models.Produto, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto


@router.put("/{id}", response_model=schemas.ProdutoOut)
def atualizar_produto(id: int, dados: schemas.ProdutoCreate, db: Session = Depends(get_db)):
    produto = db.get(models.Produto, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    verificar_categoria(db, dados.categoria_id)
    produto.nome = dados.nome
    produto.preco = dados.preco
    produto.categoria_id = dados.categoria_id
    db.commit()
    db.refresh(produto)
    return produto


@router.delete("/{id}")
def excluir_produto(id: int, db: Session = Depends(get_db)):
    produto = db.get(models.Produto, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    db.delete(produto)
    db.commit()
    return {"mensagem": "Produto removido com sucesso"}
