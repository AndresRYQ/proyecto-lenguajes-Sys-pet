from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.dependencies import CurrentUser, require_roles
from app.database.session import get_db
from app.schemas.inventario import *
from app.services import inventory_service

router=APIRouter(prefix="/inventario", tags=["inventario"])
@router.get("/productos", response_model=list[ProductoResponse])
async def productos(db: AsyncSession=Depends(get_db), _: CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))): return await inventory_service.list_products(db)
@router.post("/productos", response_model=ProductoResponse, status_code=201)
async def crear_producto(data: ProductoCreate, db=Depends(get_db), _: CurrentUser=Depends(require_roles("admin"))): return await inventory_service.create_product(db,data)
@router.put("/productos/{product_id}", response_model=ProductoResponse)
async def editar_producto(product_id:int,data:ProductoUpdate,db=Depends(get_db),_:CurrentUser=Depends(require_roles("admin"))): return await inventory_service.update_product(db,product_id,data)
@router.post("/movimientos", response_model=InventarioResponse)
async def movimiento(data:MovimientoCreate,db=Depends(get_db),user:CurrentUser=Depends(require_roles("admin","recepcionista"))): return await inventory_service.move_stock(db,data,user.id)
@router.post("/lotes")
async def lote(data:LoteCreate,db=Depends(get_db),_:CurrentUser=Depends(require_roles("admin"))): return await inventory_service.add_lot(db,data)
@router.get("/alertas")
async def alertas(db=Depends(get_db),_:CurrentUser=Depends(require_roles("admin","recepcionista","veterinario"))): return await inventory_service.alerts(db)
