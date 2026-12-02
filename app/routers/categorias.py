from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.post("/", response_model=schemas.CategoriaOut, status_code=status.HTTP_201_CREATED)
def criar_categoria(dados: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    categoria = models.Categoria(nome=dados.nome)
    db.add(categoria)
    db.commit()
    db.refresh(categoria)
    return categoria


@router.get("/", response_model=List[schemas.CategoriaOut])
def listar_categorias(nome: Optional[str] = None, db: Session = Depends(get_db)):
    consulta = db.query(models.Categoria)
    if nome:
        consulta = consulta.filter(models.Categoria.nome.ilike(f"%{nome}%"))
    return consulta.order_by(models.Categoria.nome).all()


@router.get("/{id}", response_model=schemas.CategoriaOut)
def buscar_categoria(id: int, db: Session = Depends(get_db)):
    categoria = db.get(models.Categoria, id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    return categoria


@router.put("/{id}", response_model=schemas.CategoriaOut)
def atualizar_categoria(id: int, dados: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    categoria = db.get(models.Categoria, id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    categoria.nome = dados.nome
    db.commit()
    db.refresh(categoria)
    return categoria


@router.delete("/{id}")
def excluir_categoria(id: int, db: Session = Depends(get_db)):
    categoria = db.get(models.Categoria, id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    # Trava de integridade: não exclui categoria com produtos vinculados
    if categoria.produtos:
        raise HTTPException(
            status_code=400,
            detail="Não é possível excluir: a categoria possui produtos vinculados",
        )

    db.delete(categoria)
    db.commit()
    return {"mensagem": "Categoria removida com sucesso"}
