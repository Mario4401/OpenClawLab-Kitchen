from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    categoria = Column(String, nullable=True)
    unidad = Column(String, nullable=True)
    stock_actual = Column(Float, default=0)
    stock_minimo = Column(Float, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ListaCompra(Base):
    __tablename__ = "lista_compra"

    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=True)
    nombre = Column(String, nullable=False)
    cantidad = Column(Float, default=1)
    unidad = Column(String, nullable=True)
    comprado = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Receta(Base):
    __tablename__ = "recetas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    notas = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Cupon(Base):
    __tablename__ = "cupones"

    id = Column(Integer, primary_key=True, index=True)
    supermercado = Column(String, nullable=True)
    descripcion = Column(String, nullable=False)
    fecha_caducidad = Column(String, nullable=True)
    usado = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    supermercado = Column(String, nullable=True)
    total = Column(Float, nullable=True)
    fecha = Column(String, nullable=True)
    notas = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
