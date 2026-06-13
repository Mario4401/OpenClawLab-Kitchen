from pydantic import BaseModel
from typing import Optional

class ProductoIn(BaseModel):
    nombre: str
    categoria: Optional[str] = None
    unidad: Optional[str] = None
    stock_actual: float = 0
    stock_minimo: float = 0

class ListaCompraIn(BaseModel):
    nombre: str
    cantidad: float = 1
    unidad: Optional[str] = None
    producto_id: Optional[int] = None

class RecetaIn(BaseModel):
    nombre: str
    notas: Optional[str] = None

class CuponIn(BaseModel):
    supermercado: Optional[str] = None
    descripcion: str
    fecha_caducidad: Optional[str] = None

class TicketIn(BaseModel):
    supermercado: Optional[str] = None
    total: Optional[float] = None
    fecha: Optional[str] = None
    notas: Optional[str] = None
