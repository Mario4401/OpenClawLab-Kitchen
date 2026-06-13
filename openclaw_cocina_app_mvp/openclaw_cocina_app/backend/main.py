from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pathlib import Path

from database import Base, engine, get_db
import models
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="OpenClaw Cocina API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "app": "OpenClaw Cocina API"}

@app.get("/health")
def health():
    return {"ok": True}

# PRODUCTOS
@app.get("/productos")
def listar_productos(db: Session = Depends(get_db)):
    return db.query(models.Producto).order_by(models.Producto.nombre).all()

@app.post("/productos")
def crear_producto(data: schemas.ProductoIn, db: Session = Depends(get_db)):
    item = models.Producto(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.delete("/productos/{producto_id}")
def borrar_producto(producto_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Producto, producto_id)
    if not item:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    db.delete(item)
    db.commit()
    return {"deleted": producto_id}

# LISTA COMPRA
@app.get("/lista-compra")
def listar_compra(db: Session = Depends(get_db)):
    return db.query(models.ListaCompra).order_by(models.ListaCompra.comprado, models.ListaCompra.created_at.desc()).all()

@app.post("/lista-compra")
def anadir_compra(data: schemas.ListaCompraIn, db: Session = Depends(get_db)):
    item = models.ListaCompra(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.patch("/lista-compra/{item_id}/comprado")
def marcar_comprado(item_id: int, comprado: bool = True, db: Session = Depends(get_db)):
    item = db.get(models.ListaCompra, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    item.comprado = comprado
    db.commit()
    db.refresh(item)
    return item

@app.delete("/lista-compra/{item_id}")
def borrar_compra(item_id: int, db: Session = Depends(get_db)):
    item = db.get(models.ListaCompra, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Elemento no encontrado")
    db.delete(item)
    db.commit()
    return {"deleted": item_id}

# RECETAS
@app.get("/recetas")
def listar_recetas(db: Session = Depends(get_db)):
    return db.query(models.Receta).order_by(models.Receta.created_at.desc()).all()

@app.post("/recetas")
def crear_receta(data: schemas.RecetaIn, db: Session = Depends(get_db)):
    item = models.Receta(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

# CUPONES
@app.get("/cupones")
def listar_cupones(db: Session = Depends(get_db)):
    return db.query(models.Cupon).order_by(models.Cupon.usado, models.Cupon.fecha_caducidad).all()

@app.post("/cupones")
def crear_cupon(data: schemas.CuponIn, db: Session = Depends(get_db)):
    item = models.Cupon(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.patch("/cupones/{cupon_id}/usado")
def marcar_cupon_usado(cupon_id: int, usado: bool = True, db: Session = Depends(get_db)):
    item = db.get(models.Cupon, cupon_id)
    if not item:
        raise HTTPException(status_code=404, detail="Cupón no encontrado")
    item.usado = usado
    db.commit()
    db.refresh(item)
    return item

# TICKETS
@app.get("/tickets")
def listar_tickets(db: Session = Depends(get_db)):
    return db.query(models.Ticket).order_by(models.Ticket.created_at.desc()).all()

@app.post("/tickets")
def crear_ticket(data: schemas.TicketIn, db: Session = Depends(get_db)):
    item = models.Ticket(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
