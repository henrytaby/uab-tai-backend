from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

# ==========================================================
# 1. CATEGORIAS DE PRODUCTO
# ==========================================================
class CategoryBase(SQLModel):
    name: str = Field(index=True, unique=True)
    description: Optional[str] = Field(default=None)

class Category(CategoryBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    
    # Relación: 1 Categoría tiene Múltiples(Lista) de Productos
    products: list["Product"] = Relationship(back_populates="category")

# ==========================================================
# 2. PRODUCTOS
# ==========================================================
class ProductBase(SQLModel):
    name: str = Field(index=True)
    stock: int = Field(default=0, ge=0) # Stock >= 0
    price: float = Field(default=0.0, ge=0)
    
    # Campo para la llave Foránea SQL
    category_id: int | None = Field(default=None, foreign_key="category.id")

class Product(ProductBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    
    # Relación Inversa (1 Producto tiene UNA sola Categoría madre)
    category: Optional[Category] = Relationship(back_populates="products")

# ==========================================================
# 3. SCHEMAS (Lectura/Publicos)
# ==========================================================
class CategoryPublic(CategoryBase):
    id: int
    
class ProductPublic(ProductBase):
    id: int

class ProductCreate(ProductBase):
    pass

class CategoryCreate(CategoryBase):
    pass
