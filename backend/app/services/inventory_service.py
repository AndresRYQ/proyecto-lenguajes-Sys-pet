from datetime import date, timedelta
from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.inventario import Producto, InventarioSede, MovimientoInventario, LoteProducto
from app.schemas.inventario import ProductoCreate, ProductoUpdate, MovimientoCreate, LoteCreate

async def list_products(db, sede_id=None):
    return list((await db.execute(select(Producto).where(Producto.activo.is_(True)).order_by(Producto.nombre))).scalars().all())

async def create_product(db, data):
    item = Producto(**data.model_dump()); db.add(item); await db.commit(); await db.refresh(item); return item

async def update_product(db, product_id, data):
    item = await db.get(Producto, product_id)
    if not item: raise HTTPException(404, "Producto no encontrado")
    for k,v in data.model_dump().items(): setattr(item,k,v)
    await db.commit(); await db.refresh(item); return item

async def move_stock(db: AsyncSession, data: MovimientoCreate, user_id: int):
    if data.tipo_movimiento not in {"ENTRADA", "SALIDA", "AJUSTE", "TRANSFERENCIA"}:
        raise HTTPException(422, "Tipo de movimiento inválido")
    product = await db.get(Producto, data.producto_id)
    if not product: raise HTTPException(404, "Producto no encontrado")
    inv = (await db.execute(select(InventarioSede).where(InventarioSede.producto_id==data.producto_id, InventarioSede.sede_id==data.sede_id).with_for_update())).scalar_one_or_none()
    if not inv: inv = InventarioSede(producto_id=data.producto_id, sede_id=data.sede_id, stock_actual=0); db.add(inv); await db.flush()
    if data.tipo_movimiento == "SALIDA":
        if inv.stock_actual < data.cantidad: raise HTTPException(409, "Stock insuficiente")
        inv.stock_actual -= data.cantidad
    elif data.tipo_movimiento == "ENTRADA": inv.stock_actual += data.cantidad
    elif data.tipo_movimiento == "AJUSTE": inv.stock_actual = data.cantidad
    else:
        if not data.sede_destino_id: raise HTTPException(422, "sede_destino_id es obligatorio")
        if inv.stock_actual < data.cantidad: raise HTTPException(409, "Stock insuficiente")
        inv.stock_actual -= data.cantidad
        dest = (await db.execute(select(InventarioSede).where(InventarioSede.producto_id==data.producto_id, InventarioSede.sede_id==data.sede_destino_id).with_for_update())).scalar_one_or_none()
        if not dest: dest=InventarioSede(producto_id=data.producto_id,sede_id=data.sede_destino_id,stock_actual=0); db.add(dest)
        dest.stock_actual += data.cantidad
    db.add(MovimientoInventario(producto_id=data.producto_id,sede_id=data.sede_id,tipo_movimiento=data.tipo_movimiento,cantidad=data.cantidad,motivo=data.motivo,usuario_id=user_id))
    await db.commit(); await db.refresh(inv); return inv

async def add_lot(db, data):
    if data.fecha_vencimiento < date.today(): raise HTTPException(422, "La fecha de vencimiento ya pasó")
    lot=LoteProducto(**data.model_dump()); db.add(lot); await db.commit(); await db.refresh(lot); return lot

async def alerts(db):
    low_rows = list((await db.execute(
        select(Producto, InventarioSede)
        .join(InventarioSede)
        .where(InventarioSede.stock_actual <= Producto.stock_minimo)
    )).all())
    low = [
        {
            "producto_id": product.id,
            "producto": product.nombre,
            "stock_actual": inventory.stock_actual,
            "stock_minimo": product.stock_minimo,
        }
        for product, inventory in low_rows
    ]
    expired_rows = list((await db.execute(
        select(LoteProducto)
        .where(LoteProducto.fecha_vencimiento < date.today(), LoteProducto.cantidad > 0)
    )).scalars().all())
    expiring_rows = list((await db.execute(
        select(LoteProducto)
        .where(
            LoteProducto.fecha_vencimiento.between(date.today(), date.today() + timedelta(days=30)),
            LoteProducto.cantidad > 0,
        )
    )).scalars().all())
    expired = [
        {"id": lot.id, "producto_id": lot.producto_id, "fecha_vencimiento": lot.fecha_vencimiento, "cantidad": lot.cantidad}
        for lot in expired_rows
    ]
    expiring = [
        {"id": lot.id, "producto_id": lot.producto_id, "fecha_vencimiento": lot.fecha_vencimiento, "cantidad": lot.cantidad}
        for lot in expiring_rows
    ]
    return {"bajo_stock_minimo": low, "vencidos": expired, "proximos_a_vencer": expiring}
