from pydantic import BaseModel, ConfigDict, Field


# ---------- Categoria ----------
class CategoriaBase(BaseModel):
    nome: str = Field(..., min_length=3)


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaOut(CategoriaBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Produto ----------
class ProdutoBase(BaseModel):
    nome: str = Field(..., min_length=3)
    preco: float = Field(..., gt=0)
    categoria_id: int


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoOut(BaseModel):
    id: int
    nome: str
    preco: float
    categoria_id: int
    categoria: CategoriaOut  # categoria aninhada no JSON
    model_config = ConfigDict(from_attributes=True)
